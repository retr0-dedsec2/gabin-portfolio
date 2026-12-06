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
    <div className="min-h-screen bg-[#050505] text-[#00FF66] font-mono selection:bg-[#00FF66] selection:text-black antialiased p-6 md:p-16">
      <Head>
        <title>Gabin | AI Founder & Systems Architect</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      </Head>

      <div className="max-w-4xl mx-auto border border-[#00FF66]/20 bg-[#0A0A0A] p-6 md:p-12 shadow-[0_0_50px_rgba(0,255,102,0.05)]">
        {/* Header/Nav */}
        <header className="flex justify-between items-center mb-16 pb-6 border-b border-[#00FF66]/20 text-xs">
          <div className="flex items-center gap-2">
            <span className="w-2 h-2 bg-[#00FF66] animate-pulse"></span>
            <span className="font-bold tracking-widest text-white">GABIN // FOUNDER</span>
          </div>
          <span className="text-[#00FF66]/60 bg-[#00FF66]/10 px-3 py-1 border border-[#00FF66]/30">SYS_STATUS: ONLINE</span>
        </header>

        {/* Hero */}
        <section className="mb-20">
          <div className="text-xs uppercase tracking-widest text-[#00FF66]/60 mb-3">// SYSTEMS ARCHITECT & TECH FOUNDER</div>
          <h1 className="text-4xl md:text-6xl font-extrabold mb-6 tracking-tight text-white leading-none">
            BUILD SYSTEMS.<br />
            <span className="text-[#00FF66] drop-shadow-[0_0_15px_rgba(0,255,102,0.3)]">NOT TASKS.</span>
          </h1>
          <p className="text-base md:text-lg text-gray-400 mb-8 max-w-2xl leading-relaxed">
            Building autonomous AI businesses. Founder of <span className="text-white font-semibold">Orvyn</span> & <span className="text-white font-semibold">Jarvis</span>. 
            I eliminate technical debt by deploying autonomous AI infrastructure designed for scale.
          </p>
          <div className="flex flex-wrap gap-4">
            <a href="#systems" className="bg-[#00FF66] text-black font-bold px-6 py-3 text-xs tracking-wider hover:bg-[#00cc52] transition-all shadow-[0_0_20px_rgba(0,255,102,0.2)]">
              EXPLORE SYSTEMS ↓
            </a>
            <a href="https://twitter.com/gabin_ai" target="_blank" rel="noreferrer" className="border border-[#00FF66]/40 px-6 py-3 text-xs tracking-wider hover:bg-[#00FF66]/10 text-[#00FF66] transition-all">
              TWITTER / LOG ↗
            </a>
          </div>
        </section>

        {/* Founder Spec */}
        <section className="mb-20 bg-black/60 p-6 md:p-8 border border-[#00FF66]/30 relative">
          <div className="absolute -top-3 left-4 bg-[#0A0A0A] px-2 text-xs text-[#00FF66] border border-[#00FF66]/30">// CORE_COMPETENCY</div>
          <p className="text-sm md:text-base text-gray-300 leading-relaxed mb-6">
            I approach AI not as a feature, but as the foundational engine of modern software. By prioritizing custom-built workflows, self-healing infrastructure, and zero-maintenance paradigms, I help build startups that execute like large enterprises with zero bloat.
          </p>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs text-gray-400 border-t border-[#00FF66]/20 pt-4">
            <div><span className="text-[#00FF66]">01 /</span> AI System Architecture</div>
            <div><span className="text-[#00FF66]">02 /</span> Autonomous Pipelines</div>
            <div><span className="text-[#00FF66]">03 /</span> Scalable SaaS Core</div>
          </div>
        </section>

        {/* Systems Architecture (Projects) */}
        <section id="systems" className="mb-20">
          <div className="flex items-center gap-4 mb-8">
            <h2 className="text-sm uppercase tracking-widest text-[#00FF66] font-bold">// LIVE_SYSTEMS</h2>
            <div className="h-[1px] bg-[#00FF66]/20 flex-grow"></div>
          </div>
          
          <div className="flex flex-col gap-8">
            {projects.map((project) => (
              <div key={project.name} className="border border-[#00FF66]/30 bg-black/40 p-6 md:p-8 hover:border-[#00FF66] transition-all group">
                <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-4 pb-4 border-b border-[#00FF66]/20">
                  <div>
                    <h3 className="text-2xl font-bold text-white group-hover:text-[#00FF66] transition-colors">{project.name}</h3>
                    <span className="text-xs text-[#00FF66]/70">{project.tagline}</span>
                  </div>
                  <span className="text-[10px] bg-[#00FF66]/10 border border-[#00FF66]/40 text-[#00FF66] px-3 py-1 self-start md:self-auto">STATUS: ACTIVE</span>
                </div>
                
                <p className="text-gray-300 text-sm mb-6 leading-relaxed">{project.description}</p>

                {/* Specs */}
                <div className="mb-6 bg-[#050505] p-4 border-l border-[#00FF66] text-xs">
                  <span className="text-[#00FF66]/60 block mb-2 font-bold uppercase tracking-wider">System Architecture specs:</span>
                  <ul className="list-disc list-inside text-gray-400 space-y-1.5">
                    {project.specs.map((spec, index) => (
                      <li key={index}>{spec}</li>
                    ))}
                  </ul>
                </div>

                {/* Automation Delta */}
                <div className="mb-6 text-xs bg-[#00FF66]/5 p-3 border border-[#00FF66]/20">
                  <span className="text-[#00FF66]/70 block mb-1 font-semibold">AUTOMATION DELTA:</span>
                  <span className="text-white font-bold">{project.delta}</span>
                </div>

                {/* Stack Tags */}
                <div className="flex flex-wrap gap-2 pt-2">
                  {project.stack.map((item) => (
                    <span key={item} className="text-[10px] bg-[#00FF66]/10 text-[#00FF66] border border-[#00FF66]/30 px-2 py-1">
                      {item}
                    </span>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </section>

        {/* Footer */}
        <footer className="flex flex-col md:flex-row justify-between items-center text-xs text-gray-500 border-t border-[#00FF66]/20 pt-8 gap-4">
          <span>Gabin © 2026. Architecture First.</span>
          <div className="flex gap-6">
            <a href="https://twitter.com/gabin_ai" target="_blank" rel="noreferrer" className="text-[#00FF66] hover:underline">X / Twitter ↗</a>
            <a href="https://github.com/retr0-dedsec2" target="_blank" rel="noreferrer" className="text-[#00FF66] hover:underline">GitHub ↗</a>
          </div>
        </footer>
      </div>
    </div>
  );
}
