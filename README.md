# 🕹️ Neon Games Hub

Uma coleção arcade minimalista e responsiva que reúne cinco jogos web com estética cyberpunk/synthwave, áudio procedural e suporte nativo para multiplayer em tempo real entre dispositivos.

---

## 📖 Sobre o Projeto

O **Neon Games** nasceu da vontade de criar experiências arcade rápidas, viciantes e leves para navegador, rodando sem dependências pesadas ou instalações. O projeto evoluiu de protótipos individuais focados em mecânicas puras de reflexo, ritmo e precisão até se transformar em um ecossistema unificado com progressão compartilhada, adaptação automática de desempenho e partidas competitivas via rede P2P.

---

## ⏳ Linha do Tempo e Fases de Criação

### Fase 1: Concepção e Protótipos Individuais
A ideia inicial foi explorar mecânicas clássicas de fliperama e jogos casuais sob uma identidade visual unificada — alto contraste, brilho neon sobre fundo escuro e resposta tátil imediata:

1. **Neon Piano:** Focado em ritmo e coordenação, desafiando o jogador a acertar teclas em velocidade crescente com feedback sonoro imediato.
2. **Neon Hop:** Um jogo de plataforma 3D/perspectiva baseado em saltos precisos entre blocos suspensos, exigindo cálculo de tempo e distância.
3. **Neon Pulse:** Um *endless runner* com estética synthwave, focado em reflexos rápidos para desviar de obstáculos no ritmo da batida.
4. **Cyber Catch:** Desafio de agilidade e coleta onde o jogador precisa interceptar alvos energéticos enquanto evita penalidades em ritmo acelerado.
5. **Orbit Shot:** Mecânica de precisão orbital e física angular, exigindo o momento exato para disparar e atingir alvos em movimento circular.

### Fase 2: Refinamento Audiovisual e Polimento Mecânico
Após validar o *core gameplay* de cada título separadamente, o foco passou para a sensação de impacto (*game feel*) e leveza técnica:
* **Áudio Procedural (Web Audio API):** Substituição de arquivos externos pesados por sintetizadores gerados via código em tempo real, criando efeitos sonoros dinâmicos e trilhas synth-pop responsivas às ações do jogador.
* **Feedback Visual e Física:** Adição de partículas, rastros luminosos, tremores de câmera (*screen shake*) e curvas de dificuldade progressiva para tornar cada partida mais intensa.
* **Controles Universais:** Ajuste fino para garantir a mesma precisão tanto no toque em telas móveis (*touch*) quanto no teclado e mouse no desktop.

### Fase 3: Unificação no Hub "Neon Games"
Em vez de manter cinco projetos isolados, surgiu a ideia de consolidar todo o catálogo em uma única plataforma centralizada com arquitetura compartilhada:
* **Interface Minimalista e Responsiva:** Criação de um menu principal limpo que se adapta fluidamente tanto à orientação **vertical (retrato)** quanto **horizontal (paisagem)**, permitindo jogar confortavelmente em qualquer tela.
* **Motor Gráfico Adaptativo:** Implementação de um sistema inteligente que detecta a capacidade do hardware do dispositivo e ajusta automaticamente a qualidade visual (efeitos de brilho, partículas e taxa de quadros) para manter a fluidez sem travamentos.
* **Sistema de Progressão Unificado:** Centralização de dados locais com **salvamento automático**, **placares de recordes (leaderboards)** individuais por jogo e **histórico detalhado de partidas**.
* **Trilha Sonora Dinâmica do Hub:** Adição de música de fundo procedural animada na navegação entre os jogos, mantendo a imersão desde a tela inicial.

### Fase 4: Multiplayer P2P em Tela Dividida
Para transformar a experiência solo em algo social e competitivo entre dois aparelhos:
* **Conexão Direta via PeerJS (WebRTC):** Implementação de arquitetura *Peer-to-Peer* sem necessidade de servidor intermediário complexo, conectando dois jogadores diretamente pelo navegador.
* **Modo Tela Dividida (Split-Screen):** Sincronização de estado em tempo real permitindo visualizar e disputar partidas simultâneas contra outro jogador diretamente na mesma interface.

---

## 🛠️ Stack Tecnológica

* **Core:** HTML5, CSS3, JavaScript (ES6+)
* **Gráficos & Renderização:** HTML5 Canvas / WebGL2
* **Áudio:** Web Audio API (Síntese procedural)
* **Rede Multiplayer:** PeerJS (WebRTC P2P)
* **Armazenamento:** LocalStorage API (Saves, Recordes e Histórico)

---

## ✨ Principais Recursos do Hub

* [x] **5 Jogos Completos:** Neon Piano, Neon Hop, Neon Pulse, Cyber Catch e Orbit Shot.
* [x] **Zero Dependências Externas Pesadas:** Carregamento instantâneo direto no navegador.
* [x] **Auto-Scaling Gráfico:** Detecção de performance para ajuste automático de efeitos visuais.
* [x] **Layout Híbrido:** Suporte nativo para modo retrato e paisagem.
* [x] **Multiplayer P2P:** Disputas em tempo real com tela dividida via PeerJS.
* [x] **Persistência Local:** Recordes, configurações e histórico salvos automaticamente.
