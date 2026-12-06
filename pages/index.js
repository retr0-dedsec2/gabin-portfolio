import Head from 'next/head';

const projects = [
  {
    name: 'Orvyn',
    tagline: 'Autonomous E-commerce Engine',
    description: 'Automates product sourcing, dynamic pricing, and inventory optimization using real-time market signals.',
    stack: ['AI Intelligence Engine', 'Next.js', 'Storefront API', 'Automated Middleware'],
    delta: '90% reduction in listing time & sourcing friction.',
    specs: [
      'Market intelligence crawler identifying trending assets.',
      'Custom API middleware for auto-sync to platforms.',
      'Dynamic pricing algorithms triggered by supply/demand.'
    ]
  },
  {
    name: 'Jarvis',
    tagline: 'AI Operations OS for Lean Startups',
    description: 'An autonomous management system that handles inbound inquiries, schedules, and administrative workflows.',
    stack: ['Semantic Intent Layer', 'RAG', 'Self-executing Workflows'],
    delta: '85% autonomous ticket resolution; 0 manual ops overhead.',
    specs: [
      'Semantic processing for inbound communications.',
      'Action-layer automated routing to Notion/Jira.',
      'Human-in-the-loop governance for critical ops.'
    ]
  }
];

export default function Portfolio() {
  return (
    <div className="min-h-screen bg-black text-green-500 font-mono p-6 md:p-16">
      <Head>
        <title>Gabin | AI Founder & Systems Architect</title>
      </Head>

      <main className="max-w-4xl mx-auto">
        {/* Header/Nav */}
        <header className="flex justify-between items-center mb-16 pb-4 border-b border-green-900/50">
          <span className="font-bold text-white tracking-widest">GABIN // FOUNDER</span>
          <span className="text-xs text-gray-500">SYS_STATUS: ONLINE</span>
        </header>

        {/* Hero */}
        <section className="mb-24">
          <h1 className="text-4xl md:text-6xl font-extrabold mb-6 tracking-tight text-white">
            BUILD SYSTEMS.<br />
            <span className="text-green-500">NOT TASKS.</span>
          </h1>
          <p className="text-lg md:text-xl text-gray-400 mb-8 max-w-2xl leading-relaxed">
            Tech Founder & AI Architect. Building <span className="text-white">Orvyn</span> & <span className="text-white">Jarvis</span>. 
            I eliminate technical debt by deploying autonomous AI infrastructure designed for scale.
          </p>
          <div className="flex flex-wrap gap-4">
            <a href="#systems" className="border border-green-500 px-6 py-3 text-sm hover:bg-green-500 hover:text-black transition-all">
              SYSTEMS ARCHITECTURE ↓
            </a>
            <a href="https://twitter.com/gabin_ai" target="_blank" rel="noreferrer" className="border border-gray-800 px-6 py-3 text-sm hover:border-gray-600 text-gray-400 transition-all">
              BUILD-IN-PUBLIC LOG ↗
            </a>
          </div>
        </section>

        {/* Founder Spec */}
        <section className="mb-24 bg-gray-950/40 p-8 border border-green-900/30 rounded-lg">
          <h2 className="text-xs uppercase tracking-widest text-green-400 mb-4">// Core Competency</h2>
          <p className="text-base md:text-lg text-gray-300 leading-relaxed mb-6">
            I approach AI not as a feature, but as the foundational engine of modern software. By prioritizing custom-built workflows, self-healing infrastructure, and zero-maintenance paradigms, I help build startups that execute like large enterprises with zero bloat.
          </p>
          <div className="grid grid-cols-2 md:grid-cols-3 gap-4 text-xs text-gray-400 border-t border-green-900/30 pt-4">
            <div><span className="text-green-500">01 /</span> AI System Architecture</div>
            <div><span className="text-green-500">02 /</span> Autonomous Pipelines</div>
            <div><span className="text-green-500">03 /</span> Scalable SaaS Core</div>
          </div>
        </section>

        {/* Systems Architecture (Projects) */}
        <section id="systems" className="mb-24">
          <h2 className="text-xs uppercase tracking-widest text-gray-500 mb-8">// Live Systems</h2>
          <div className="flex flex-col gap-12">
            {projects.map((project) => (
              <div key={project.name} className="border border-green-900/50 bg-black p-6 md:p-8 hover:border-green-500/80 transition-all">
                <div className="flex justify-between items-start mb-4">
                  <div>
                    <h3 className="text-2xl font-bold text-white mb-1">{project.name}</h3>
                    <span className="text-xs text-gray-400">{project.tagline}</span>
                  </div>
                  <span className="text-xs border border-green-900 text-green-400 px-2 py-1">SYS:ACTIVE</span>
                </div>
                
                <p className="text-gray-300 text-sm mb-6">{project.description}</p>

                {/* Specs */}
                <div className="mb-6 bg-gray-950 p-4 border-l-2 border-green-500 text-xs">
                  <span className="text-gray-500 block mb-2 font-bold uppercase">System Features:</span>
                  <ul className="list-disc list-inside text-gray-400 space-y-1">
                    {project.specs.map((spec, index) => (
                      <li key={index}>{spec}</li>
                    ))}
                  </ul>
                </div>

                {/* Automation Delta */}
                <div className="mb-6 text-xs">
                  <span className="text-gray-500 block">AUTOMATION DELTA:</span>
                  <span className="text-white font-bold">{project.delta}</span>
                </div>

                {/* Stack Tags */}
                <div className="flex flex-wrap gap-2 pt-4 border-t border-green-900/30">
                  {project.stack.map((item) => (
                    <span key={item} className="text-[10px] bg-green-950/40 text-green-400 border border-green-900/40 px-2 py-1">
                      {item}
                    </span>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </section>

        {/* Footer */}
        <footer className="flex flex-col md:flex-row justify-between items-center text-xs text-gray-600 border-t border-green-900/30 pt-8">
          <span>Gabin © 2026. Built with Next.js & Tailwind.</span>
          <div className="flex gap-4 mt-4 md:mt-0">
            <a href="https://twitter.com/gabin_ai" className="hover:text-green-500 transition-colors">X / Twitter</a>
            <a href="https://github.com" className="hover:text-green-500 transition-colors">GitHub</a>
          </div>
        </footer>
      </main>
    </div>
  );
}
