import http from 'k6/http';
import { check, sleep } from 'k6';

// Matches the local study API and the search terms in queries.csv.
const words = ['phone', 'laptop', 'book', 'camera', 'tablet'];
const baseUrl = __ENV.BASE_URL || 'http://127.0.0.1:8765';

export const options = {
  scenarios: {
    load_10: { executor: 'constant-vus', vus: 10, duration: '15s', startTime: '0s' },
    load_50: { executor: 'constant-vus', vus: 50, duration: '15s', startTime: '20s' },
    load_100: { executor: 'constant-vus', vus: 100, duration: '15s', startTime: '40s' },
  },
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<1000'],
  },
};

export default function () {
  const q = words[(__VU + __ITER) % words.length];
  const response = http.get(`${baseUrl}/search?q=${q}`, { tags: { endpoint: 'search' } });
  check(response, {
    'HTTP 200': r => r.status === 200,
    'matching query': r => r.status === 200 && r.json('query') === q,
    'results exist': r => r.status === 200 && r.json('count') > 0,
  });
  sleep(1);
}
