/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import React, { useState } from 'react';
import { 
  Shield, 
  Search, 
  Network, 
  Lock, 
  AlertCircle, 
  History, 
  Database, 
  Activity,
  ChevronRight,
  TrendingUp,
  Fingerprint
} from 'lucide-react';
import { motion } from 'motion/react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Separator } from '@/components/ui/separator';

export default function App() {
  const [activeTab, setActiveTab] = useState('overview');

  return (
    <div className="min-h-screen bg-[#050505] text-slate-200 font-sans selection:bg-red-500/30">
      {/* Top Navigation Bar */}
      <header className="border-b border-slate-800 bg-black/80 backdrop-blur-xl sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 h-16 flex items-center justify-between">
          <div className="flex items-center gap-4">
            <div className="p-2 bg-red-600/10 border border-red-600/20 rounded-lg shadow-[0_0_15px_rgba(220,38,38,0.1)]">
              <Shield className="w-6 h-6 text-red-500" />
            </div>
            <div>
              <h1 className="font-bold text-lg tracking-tight text-white">FinShield <span className="text-red-500 font-mono">Graph-V1</span></h1>
              <p className="text-[10px] text-slate-500 font-mono uppercase tracking-widest">Autonomous Fraud Investigation Unit</p>
            </div>
          </div>
          
          <div className="flex items-center gap-6">
            <div className="hidden md:flex items-center gap-2 px-3 py-1 bg-slate-900/50 border border-slate-800 rounded-full">
              <div className="w-2 h-2 bg-emerald-500 rounded-full animate-pulse" />
              <span className="text-[10px] font-mono text-slate-400">ENV_READY: PORT_7860</span>
            </div>
            <div className="flex gap-2">
              <Button variant="outline" size="sm" className="border-slate-800 hover:bg-slate-900 text-slate-300">
                <History className="w-4 h-4 mr-2" />
                Load Checkpoint
              </Button>
              <Button variant="outline" size="sm" className="border-slate-800 hover:bg-slate-900 text-slate-300">
                <Database className="w-4 h-4 mr-2" />
                Save Checkpoint
              </Button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-8">
        <Tabs defaultValue="overview" className="space-y-8" onValueChange={setActiveTab}>
          <div className="flex items-center justify-between">
            <TabsList className="bg-slate-900/50 border border-slate-800 p-1">
              <TabsTrigger value="overview" className="data-[state=active]:bg-red-600 data-[state=active]:text-white">
                <Activity className="w-4 h-4 mr-2" />
                Mission Control
              </TabsTrigger>
              <TabsTrigger value="tasks" className="data-[state=active]:bg-red-600 data-[state=active]:text-white">
                <Network className="w-4 h-4 mr-2" />
                Investigation Tasks
              </TabsTrigger>
              <TabsTrigger value="logs" className="data-[state=active]:bg-red-600 data-[state=active]:text-white">
                <History className="w-4 h-4 mr-2" />
                Action Logs
              </TabsTrigger>
            </TabsList>
            
            <div className="flex items-center gap-4 text-xs font-mono">
              <span className="text-slate-500">SESSION_ID:</span>
              <span className="text-red-400">FS-992-X</span>
            </div>
          </div>

          <TabsContent value="overview" className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
              <MetricCard 
                title="Total Accounts" 
                value="1,050" 
                icon={<Fingerprint className="w-4 h-4 text-blue-400" />}
                trend="+5% vs baseline"
              />
              <MetricCard 
                title="Transactions" 
                value="10,000+" 
                icon={<TrendingUp className="w-4 h-4 text-emerald-400" />}
                trend="Real-time stream"
              />
              <MetricCard 
                title="Hidden Patterns" 
                value="3" 
                icon={<AlertCircle className="w-4 h-4 text-red-400" />}
                trend="Mule, Chain, Ring"
              />
              <MetricCard 
                title="Baseline Score" 
                value="0.85" 
                icon={<Shield className="w-4 h-4 text-purple-400" />}
                trend="GPT-4o benchmark"
              />
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              <Card className="lg:col-span-2 bg-slate-900/50 border-slate-800 backdrop-blur-sm">
                <CardHeader>
                  <CardTitle className="text-white flex items-center gap-2">
                    <Network className="w-5 h-5 text-red-500" />
                    Graph Topology
                  </CardTitle>
                  <CardDescription className="text-slate-500">
                    Synthetic transaction graph with embedded money laundering layering patterns.
                  </CardDescription>
                </CardHeader>
                <CardContent className="h-[400px] flex items-center justify-center relative overflow-hidden">
                  <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,rgba(220,38,38,0.05)_0%,transparent_70%)]" />
                  <div className="z-10 text-center space-y-4">
                    <div className="flex justify-center">
                      <div className="relative">
                        <div className="absolute inset-0 bg-red-500/20 blur-2xl rounded-full" />
                        <Network className="w-24 h-24 text-slate-800 relative z-10" />
                      </div>
                    </div>
                    <p className="text-sm text-slate-500 font-mono italic">
                      [GRAPH_RENDER_PENDING_AGENT_INIT]
                    </p>
                    <div className="flex gap-2 justify-center">
                      <Badge variant="outline" className="border-slate-800 text-slate-500">1,050 Nodes</Badge>
                      <Badge variant="outline" className="border-slate-800 text-slate-500">10,000 Edges</Badge>
                    </div>
                  </div>
                </CardContent>
              </Card>

              <Card className="bg-slate-900/50 border-slate-800">
                <CardHeader>
                  <CardTitle className="text-white">API Endpoints</CardTitle>
                  <CardDescription className="text-slate-500">Exposed via FastAPI for external agents.</CardDescription>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div className="space-y-2">
                    <div className="p-3 bg-black/40 rounded-lg border border-slate-800 flex items-center justify-between">
                      <code className="text-[10px] text-blue-400">POST /reset</code>
                      <Badge variant="outline" className="text-[9px] border-blue-900/50 text-blue-500">Task Init</Badge>
                    </div>
                    <div className="p-3 bg-black/40 rounded-lg border border-slate-800 flex items-center justify-between">
                      <code className="text-[10px] text-amber-400">GET /tasks</code>
                      <Badge variant="outline" className="text-[9px] border-amber-900/50 text-amber-500">List Tasks</Badge>
                    </div>
                    <div className="p-3 bg-black/40 rounded-lg border border-slate-800 flex items-center justify-between">
                      <code className="text-[10px] text-emerald-400">POST /step</code>
                      <Badge variant="outline" className="text-[9px] border-emerald-900/50 text-emerald-500">Action</Badge>
                    </div>
                    <div className="p-3 bg-black/40 rounded-lg border border-slate-800 flex items-center justify-between">
                      <code className="text-[10px] text-blue-300">POST /filter</code>
                      <Badge variant="outline" className="text-[9px] border-blue-900/50 text-blue-400">Filter TX</Badge>
                    </div>
                    <div className="p-3 bg-black/40 rounded-lg border border-slate-800 flex items-center justify-between">
                      <code className="text-[10px] text-purple-400">GET /state</code>
                      <Badge variant="outline" className="text-[9px] border-purple-900/50 text-purple-500">Full State</Badge>
                    </div>
                    <div className="p-3 bg-black/40 rounded-lg border border-slate-800 flex items-center justify-between">
                      <code className="text-[10px] text-pink-400">POST /save</code>
                      <Badge variant="outline" className="text-[9px] border-pink-900/50 text-pink-500">Checkpoint</Badge>
                    </div>
                    <div className="p-3 bg-black/40 rounded-lg border border-slate-800 flex items-center justify-between">
                      <code className="text-[10px] text-cyan-400">POST /load</code>
                      <Badge variant="outline" className="text-[9px] border-cyan-900/50 text-cyan-500">Restore</Badge>
                    </div>
                  </div>
                  <Separator className="bg-slate-800 my-4" />
                  <div className="p-4 bg-red-600/5 rounded-lg border border-red-900/20">
                    <p className="text-[10px] font-mono text-red-400 uppercase mb-2">Server Status</p>
                    <div className="flex items-center gap-2">
                      <div className="w-2 h-2 bg-emerald-500 rounded-full animate-pulse" />
                      <span className="text-xs text-slate-300">Listening on port 7860</span>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </div>
          </TabsContent>

          <TabsContent value="tasks" className="space-y-4">
            <TaskCard 
              id="EASY" 
              name="Surface Triage" 
              desc="Identify a single high-velocity 'mule' account from a provided list."
              reward="1.0 Max"
            />
            <TaskCard 
              id="MEDIUM" 
              name="Layering Detection" 
              desc="Trace a 'peeling chain' where one large deposit is split into 10+ small transfers."
              reward="1.0 Max"
            />
            <TaskCard 
              id="HARD" 
              name="The Ring" 
              desc="Map a circular laundering ring where funds return to the source through shell companies."
              reward="1.0 Max"
            />
          </TabsContent>

          <TabsContent value="logs">
            <Card className="bg-slate-950 border-slate-800">
              <ScrollArea className="h-[500px] p-6">
                <div className="space-y-2 font-mono text-xs">
                  <LogEntry time="08:00:01" type="START" msg="Initializing FinShield-Graph-V1..." />
                  <LogEntry time="08:00:02" type="INFO" msg="Generating synthetic graph: 1050 nodes, 10000 edges" />
                  <LogEntry time="08:00:03" type="INFO" msg="Injecting fraud patterns: [MULE_001, PEEL_CHAIN_A, RING_ALPHA]" />
                  <LogEntry time="08:00:04" type="WAIT" msg="Awaiting agent connection on port 7860..." />
                  <div className="pt-4 text-slate-600 italic">No agent activity recorded yet.</div>
                </div>
              </ScrollArea>
            </Card>
          </TabsContent>
        </Tabs>
      </main>
    </div>
  );
}

function MetricCard({ title, value, icon, trend }: { title: string, value: string, icon: React.ReactNode, trend: string }) {
  return (
    <Card className="bg-slate-900/50 border-slate-800 hover:border-red-900/50 transition-colors group">
      <CardContent className="p-6">
        <div className="flex items-center justify-between mb-4">
          <div className="p-2 bg-slate-950 rounded-lg border border-slate-800 group-hover:scale-110 transition-transform">
            {icon}
          </div>
          <span className="text-[10px] font-mono text-slate-500">{trend}</span>
        </div>
        <p className="text-xs text-slate-500 font-medium mb-1">{title}</p>
        <h4 className="text-2xl font-bold text-white tracking-tight">{value}</h4>
      </CardContent>
    </Card>
  );
}

function ToolItem({ icon, name, desc }: { icon: React.ReactNode, name: string, desc: string }) {
  return (
    <div className="flex items-center gap-3 p-2 rounded-lg hover:bg-slate-800/50 transition-colors cursor-default">
      <div className="p-1.5 bg-slate-950 rounded border border-slate-800">
        {icon}
      </div>
      <div>
        <p className="text-xs font-mono font-bold text-slate-300">{name}</p>
        <p className="text-[10px] text-slate-500">{desc}</p>
      </div>
    </div>
  );
}

function TaskCard({ id, name, desc, reward }: { id: string, name: string, desc: string, reward: string }) {
  return (
    <Card className="bg-slate-900/50 border-slate-800 hover:bg-slate-900 transition-colors group">
      <CardContent className="p-6 flex items-center justify-between gap-6">
        <div className="flex items-center gap-6">
          <div className="w-12 h-12 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-center font-mono text-xs font-bold text-red-500">
            {id}
          </div>
          <div>
            <h4 className="font-bold text-white group-hover:text-red-400 transition-colors">{name}</h4>
            <p className="text-sm text-slate-500 max-w-xl">{desc}</p>
          </div>
        </div>
        <div className="text-right">
          <p className="text-[10px] font-mono text-slate-600 uppercase mb-1">Max Reward</p>
          <Badge variant="outline" className="border-emerald-900/50 text-emerald-500 bg-emerald-500/5">
            {reward}
          </Badge>
        </div>
      </CardContent>
    </Card>
  );
}

function LogEntry({ time, type, msg }: { time: string, type: string, msg: string }) {
  const typeColor = {
    'START': 'text-blue-400',
    'INFO': 'text-slate-400',
    'WAIT': 'text-amber-400',
    'STEP': 'text-emerald-400',
    'END': 'text-purple-400'
  }[type] || 'text-slate-400';

  return (
    <div className="flex gap-4">
      <span className="text-slate-600">[{time}]</span>
      <span className={`font-bold w-12 ${typeColor}`}>[{type}]</span>
      <span className="text-slate-300">{msg}</span>
    </div>
  );
}
