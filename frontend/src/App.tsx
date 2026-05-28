import { MetricCard } from './components/MetricCard';

const platformSignals = [
  { label: 'Clusters', value: '12', detail: 'Multi-region Kubernetes estates' },
  { label: 'Deployments', value: '184', detail: 'Rolling releases in flight' },
  { label: 'Alerts', value: '7', detail: 'Actionable SRE notifications' },
  { label: 'Policy', value: '98%', detail: 'Security gate pass rate' }
];

const serviceHealth = [
  ['Auth Service', 'Healthy', 'JWT, OAuth2, RBAC'],
  ['Order Service', 'Healthy', 'Transactional workflows'],
  ['Notification Service', 'Degraded', 'Queue lag detected'],
  ['Analytics Service', 'Healthy', 'Metrics aggregation']
] as const;

export default function App() {
  return (
    <main className="shell">
      <section className="hero">
        <div>
          <span className="eyebrow">Enterprise Cloud Native DevSecOps Platform</span>
          <h1>Operate infrastructure, deployments, security, and observability from one control plane.</h1>
          <p>
            A production-oriented dashboard for platform engineers, SRE teams, and security teams managing
            cloud-native systems across the full delivery lifecycle.
          </p>
        </div>
        <div className="hero-panel">
          <div className="status-chip">GitOps synced</div>
          <div className="status-chip accent">Security gates enforced</div>
          <div className="status-chip">Prometheus live</div>
          <div className="status-chip">ArgoCD ready</div>
        </div>
      </section>

      <section className="metrics-grid">
        {platformSignals.map((item) => (
          <MetricCard key={item.label} {...item} />
        ))}
      </section>

      <section className="content-grid">
        <article className="panel">
          <h2>Service Health</h2>
          <div className="service-list">
            {serviceHealth.map(([name, state, note]) => (
              <div className="service-row" key={name}>
                <div>
                  <strong>{name}</strong>
                  <span>{note}</span>
                </div>
                <span className={state === 'Healthy' ? 'pill success' : 'pill warning'}>{state}</span>
              </div>
            ))}
          </div>
        </article>

        <article className="panel">
          <h2>Operational Scope</h2>
          <ul className="scope-list">
            <li>Authentication, RBAC, and JWT token workflows</li>
            <li>Order processing, async notifications, and analytics pipelines</li>
            <li>Dockerized services behind NGINX ingress and Kubernetes orchestration</li>
            <li>Prometheus, Grafana, Loki, Trivy, Bandit, SonarQube, Jenkins, and GitHub Actions</li>
          </ul>
        </article>
      </section>
    </main>
  );
}
