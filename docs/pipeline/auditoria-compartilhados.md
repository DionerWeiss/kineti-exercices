# Auditoria de vídeos compartilhados e divergências texto × vídeo

Gerado a partir de `app/(app)/catalogo/catalogo.json` e `tool/mannequin/jobs.json`.

## Resumo quantitativo

- **Total de exercícios no catálogo:** 1223 (688 vídeos únicos)
- **Vídeos compartilhados (> 1 exercício):** 265 vídeos cobrindo 800 exercícios (65.4%)
  - **Corpo inteiro (`kineti` / `deskbreak`) — Prioridade Alta (contradição clara texto × vídeo):** 87 vídeos (309 exercícios)
  - **Corpo inteiro — Prioridade Média (divergência leve / variação próxima):** 101 vídeos (260 exercícios)
  - **Corpo inteiro — Sinônimos / equivalentes seguros:** 69 vídeos (156 exercícios)
  - **Close-ups de mão (`lib: "hand"`):** 8 vídeos (75 exercícios)
- **Vídeos não compartilhados com `match: "próximo"`:** 129 vídeos

---

## 1. Prioridade Alta · Corpo inteiro (contradição clara texto × vídeo)

Vídeos onde o movimento ou acessório exibido contradiz instruções importantes do texto (ex.: músculo-alvo diferente, apoio errado, acessório ausente, sentado vs deitado, unilateral vs bilateral).

### `kineti-forward-lunge` (10 exercícios · `lib: kineti` · props: `nenhum`)

- **Afundo** (Joelhos): `673c9258e10df73c8302d77e` [igual] — braços: PP com cotovelos dobrados junto ao corpo; nosso braços soltos
- **Avanço frontal** (Joelhos): `65a9272153a15212d048ea39` [próximo] — PP abre os braços para os lados durante a descida
- **Avanço** (Joelhos): `673c9258e10df73c8302d757` [igual]; `660a61776a80d359d40dce5b` [próximo] — PP com mãos na cintura
- **Avanço alternado** (Joelhos): `65b09dc54ad825d03040721f` [próximo] — PP com mãos na cintura; `65a9272153a15212d048ea46` [próximo] — PP com mãos na cintura
- **Avanço alternado com apoio lateral** (Joelhos): `660a6145b08ac7518f1f7f31` [removido] — apoio lateral numa cadeira (acessório ausente)
- **Avanço em relógio** (Joelhos): `65a9272153a15212d048ea35` [removido] — avanço em várias direções (relógio)
- **Passo à frente com controle de alinhamento** (Joelhos): `65a9272053a15212d048e613` [removido] — passo curto com calcanhar primeiro e joelho só levemente dobrado
- **Avanço frontal saindo de almofada de equilíbrio** (Joelhos): `660a6144b08ac7518f1f7dab` [removido] — sai de uma almofada de equilíbrio
- **Avanço frontal sobre almofada de equilíbrio** (Joelhos): `660a6144b08ac7518f1f7dac` [removido] — pisa numa almofada de equilíbrio
- **Afundo frontal no Bosu** (Joelhos): `660a6145b08ac7518f1f80cb` [removido] — pisa num Bosu

### `protraction-retraction` (8 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Protusão e retração de escápulas** (Ombros e escápulas): `65a9272153a15212d048ea55` [próximo] — PP com braços relaxados ao lado do corpo
- **Protusão escapular em pé (Serratus punch)** (Ombros e escápulas): `65a9272153a15212d048e933` [igual]
- **Protração e retração de escápulas** (Ombros e escápulas): `65b09dc54ad825d030407302` [próximo] — PP com braços relaxados ao lado do corpo
- **Pró-retração escapular na parede** (Ombros e escápulas): `660a6145b08ac7518f1f7f7b` [próximo] — PP com mãos apoiadas na parede
- **Protração e retração escapular na parede** (Ombros e escápulas): `660a6145b08ac7518f1f7ff2` [próximo] — PP com mãos apoiadas na parede
- **Protração escapular unilateral em pé** (Ombros e escápulas): `65a9272153a15212d048e95c` [igual] — PP unilateral
- **Protusão escapular na parede** (Ombros e escápulas): `660a6145b08ac7518f1f8119` [próximo] — PP com mãos apoiadas na parede
- **Protração escapular na parede** (Ombros e escápulas): `664744bf5c2c1f75d4d71dab` [próximo] — PP com mãos apoiadas na parede

### `straight-leg-raise` (8 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Elevação da perna estendida (SLR) em decúbito dorsal** (Joelhos): `65b09dc54ad825d03040733a` [igual] — PP na maca
- **Elevação de perna estendida (SLR)** (Joelhos): `65b09dc54ad825d030407348` [igual] — PP na maca
- **Elevação de perna esticada (SLR)** (Joelhos): `65a9272053a15212d048e825` [igual] — PP na maca com travesseiro
- **Elevação da perna estendida em decúbito dorsal** (Joelhos): `660a61776a80d359d40dce9c` [igual]
- **Elevação de perna estendida (supino)** (Joelhos): `65a9272053a15212d048e808` [igual] — PP sobe até a vertical e desce sem tocar o chão
- **Elevação de perna estendida com ativação de transverso** (Joelhos): `65a9272053a15212d048e4e2` [próximo] — PP com a outra perna esticada, mãos no quadril, elevação pequena
- **Elevação de perna estendida com estabilização** (Joelhos): `65a9272053a15212d048e83b` [próximo] — PP leva joelho ao peito, estende para cima e desce a perna esticada
- **Elevação de perna estendida com joelho oposto flexionado** (Joelhos): `65a9272053a15212d048e862` [próximo] — PP mantém o joelho oposto dobrado a 90° no ar

### `kineti-step-up-alternate` (7 exercícios · `lib: kineti` · props: `step`)

- **Subida e descida de degrau** (Joelhos): `660a6145b08ac7518f1f80d8` [igual] — PP com mãos na cintura
- **Subida no step alternada** (Joelhos): `65b09dc54ad825d030407347` [igual]
- **Subida e descida no step com olhos fechados** (Joelhos): `65a9272053a15212d048e623` [próximo] — PP de olhos fechados
- **Subida no degrau com aquecimento de marcha** (Joelhos): `65a9272053a15212d048e7f4` [igual] — PP inclui marcha de aquecimento antes
- **Subida no degrau com apoio lateral (alternado)** (Joelhos): `65a9272053a15212d048e734` [próximo] — PP com apoio lateral numa cadeira
- **Subida e passagem sobre degrau** (Joelhos): `65a9272153a15212d048ea05` [próximo] — PP passa por cima e desce do outro lado
- **Subida no step cruzada** (Joelhos): `65a9272053a15212d048e62e` [próximo] — PP sobe de lado cruzando a perna à frente

### `wall-calf-stretch` (7 exercícios · `lib: deskbreak` · props: `wall`)

- **Alongamento de panturrilha em pé com apoio** (Tornozelos e pés): `660a6144b08ac7518f1f7e7f` [igual] — mãos na parede em vez da cadeira
- **Alongamento do sóleo em pé com apoio** (Tornozelos e pés): `65a9272053a15212d048e537` [próximo] — joelho de trás reto (gastrocnêmio); PP flexiona os dois (sóleo)
- **Alongamento de panturrilha e fáscia plantar na parede** (Tornozelos e pés): `660a6144b08ac7518f1f7e85` [próximo] — pé de trás no chão; PP ponta do pé apoiada na parede
- **Alongamento de sóleo e fáscia plantar com dedos na parede** (Tornozelos e pés): `660a6145b08ac7518f1f80bf` [próximo] — PP dedos na parede e joelho flexionado (sóleo/fáscia)
- **Alongamento de sóleo em pé com apoio** (Tornozelos e pés): `660a6145b08ac7518f1f80bb` [próximo] — PP ponta do pé no degrau, joelho levemente flexionado
- **Alongamento de panturrilha com apoio de toalha** (Tornozelos e pés): `664744bf5c2c1f75d4d71d8b` [próximo] — PP dois pés sobre toalha enrolada, apoio na mesa
- **Alongamento de panturrilha com faixa elástica em pé** (Tornozelos e pés): `660a6144b08ac7518f1f7e83` [próximo] — sem faixa elástica no tornozelo

### `calf-raise` (6 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Elevação de calcanhares em pé** (Tornozelos e pés): `65b09dc54ad825d03040724a` [igual] — PP com braços ao lado do corpo
- **Panturrilha em pé** (Tornozelos e pés): `673c9258e10df73c8302d7c9` [igual] — PP com braços ao lado do corpo
- **Elevação de calcanhares em agachamento sumô** (Tornozelos e pés): `65a9272053a15212d048e534` [próximo] — PP em agachamento sumô com joelhos dobrados, mãos na cintura
- **Elevação de calcanhares com pés para fora** (Tornozelos e pés): `65a9272053a15212d048e51d` [igual] — PP com pontas dos pés para fora
- **Panturrilha com pés para dentro** (Tornozelos e pés): `65a9272053a15212d048e520` [igual] — PP com pontas dos pés para dentro
- **Elevação de calcanhares com apoio intermitente** (Tornozelos e pés): `65a9272053a15212d048e61d` [próximo] — PP de frente para mesa/maca, solta o apoio das mãos no topo

### `kineti-side-lying-clamshell` (6 exercícios · `lib: kineti` · props: `nenhum`)

- **Exercício da Ostra (Clamshell)** (Quadril e glúteos): `65a9272053a15212d048e73e` [igual] — PP com toalha entre os joelhos
- **Abdução de quadril com rotação externa em decúbito lateral** (Quadril e glúteos): `65b09dc54ad825d03040724d` [próximo] — PP afasta pés também, eleva a perna toda com rotação externa
- **Exercício da Ostra** (Quadril e glúteos): `660a6144b08ac7518f1f7ca8` [igual] — PP com toalha sob o tornozelo
- **Ostra (Clamshell)** (Quadril e glúteos): `660a6144b08ac7518f1f7e3f` [igual] — PP com toalha entre os joelhos
- **Isometria de abdutores de quadril em decúbito lateral** (Quadril e glúteos): `660a6145b08ac7518f1f7f04` [próximo] — PP isometria sem mover o joelho
- **Adução isométrica de quadril com bola (deitado de lado)** (Quadril e glúteos): `65b09dc54ad825d0304072dc` [removido] — PP aperta bola entre joelhos (adução isométrica)

### `kineti-tandem-stance-supported` (6 exercícios · `lib: kineti` · props: `side`)

- **Equilíbrio em base tandem com rotação de cabeça e olhos fechados** (Equilíbrio e prevenção de quedas): `660a6144b08ac7518f1f7dc6` [próximo] — sem rotação da cabeça visível; mão apoiada; olhos fechados
- **Equilíbrio em base tandem com rotação de cabeça** (Equilíbrio e prevenção de quedas): `65a9272053a15212d048e5e3` [próximo] — sem rotação da cabeça visível; mão apoiada na cadeira
- **Postura em tandem com apoio de cadeira** (Equilíbrio e prevenção de quedas): `660a6144b08ac7518f1f7dbb` [igual] — uma mão na cadeira lateral vs duas no encosto
- **Equilíbrio em base semi-tandem com apoio** (Equilíbrio e prevenção de quedas): `660a6144b08ac7518f1f7dbf` [próximo] — tandem completo vs semi-tandem do PP
- **Equilíbrio em Tandem com Rotação de Cabeça e Fixação do Olhar** (Equilíbrio e prevenção de quedas): `65b09dc54ad825d0304073d3` [próximo] — sem rotação da cabeça com olhar fixo; mão apoiada
- **Equilíbrio em tandem com rotação de cabeça e olhar fixo** (Equilíbrio e prevenção de quedas): `65a9272153a15212d048eaf3` [próximo] — sem rotação da cabeça com olhar fixo; mão apoiada

### `march-in-place` (6 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Marcha estacionária com balanço de braços** (Marcha e capacidade funcional): `65b09dc54ad825d0304072ef` [próximo] — joelho sobe pouco; PP até altura do quadril, cadeira ao lado
- **Marcha estacionária** (Marcha e capacidade funcional): `65a9272053a15212d048e62c` [próximo] — joelho sobe pouco; PP até altura do quadril; `65a9272053a15212d048e609` [próximo] — joelho sobe pouco; PP leva joelho ao peito
- **Caminhada rápida estacionária com balanço de braços** (Marcha e capacidade funcional): `673c9258e10df73c8302d7e1` [igual] — PP base escalonada e ritmo mais rápido
- **Marcha com elevação de joelhos e braço oposto** (Marcha e capacidade funcional): `65a9272053a15212d048e5ee` [próximo] — PP caminha para frente, joelho alto e braço oposto elevado à frente
- **Marcha estacionária com braços** (Marcha e capacidade funcional): `65a9272053a15212d048e60f` [próximo] — PP eleva braço oposto à frente; joelho mais alto
- **Marcha estacionária com alvo nas mãos** (Marcha e capacidade funcional): `65a9272053a15212d048e549` [próximo] — PP braço estático como alvo, joelho toca a palma

### `chair-wrist-stretch` (5 exercícios · `lib: deskbreak` · props: `chair`)

- **Alongamento de flexores de punho sentado** (Cotovelos, punhos e mãos): `65b09dc54ad825d0304071fa` [igual]
- **Alongamento ativo bilateral de flexores de punho** (Cotovelos, punhos e mãos): `65b09dc54ad825d03040721d` [próximo] — PP ativo bilateral, sem a outra mão puxando os dedos
- **Alongamento de flexores de punho na mesa** (Cotovelos, punhos e mãos): `660a6145b08ac7518f1f8199` [próximo] — PP em pé com palma apoiada na mesa, sem ajuda da outra mão
- **Alongamento ativo bilateral de extensores de punho** (Cotovelos, punhos e mãos): `65b09dc54ad825d03040721c` [removido] — PP alonga extensores: punhos dobrados para baixo, bilateral
- **Alongamento passivo de flexão de punho na mesa** (Cotovelos, punhos e mãos): `660a6145b08ac7518f1f819e` [removido] — PP em pé, dorso da mão na mesa: flexão passiva de punho

### `clock-reach-foot` (5 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Passo no relógio** (Equilíbrio e prevenção de quedas): `65a9272053a15212d048e6e8` [próximo] — PP dá passos completos; nosso só toques curtos do pé
- **Toque nos marcadores em pé** (Equilíbrio e prevenção de quedas): `65a9272053a15212d048e6e5` [próximo] — sem marcadores no chão; PP mãos na cintura
- **Equilíbrio unipodal em almofada com toques no chão (relógio)** (Equilíbrio e prevenção de quedas): `660a6144b08ac7518f1f7d9f` [próximo] — sem almofada e sem apoio na parede
- **Equilíbrio Unipodal com Toque no Cone** (Equilíbrio e prevenção de quedas): `660a6144b08ac7518f1f7d9e` [próximo] — sem cone e sem cadeira de apoio
- **Relógio de propriocepção com elástico** (Equilíbrio e prevenção de quedas): `660a6145b08ac7518f1f7f68` [próximo] — sem faixa elástica no tornozelo

### `heel-to-toe-walk-in-place` (5 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Marcha tandem** (Equilíbrio e prevenção de quedas): `65a9272053a15212d048e5f2` [próximo] — PP caminha avançando em linha, sem apoio
- **Caminhada pé ante pé (Tandem)** (Equilíbrio e prevenção de quedas): `664744bf5c2c1f75d4d71e34` [próximo] — PP caminha avançando em linha, sem apoio
- **Marcha tandem (pé ante pé)** (Equilíbrio e prevenção de quedas): `660a6144b08ac7518f1f7e8b` [próximo] — PP caminha avançando em linha, sem apoio
- **Caminhada tandem com rotação de cabeça** (Equilíbrio e prevenção de quedas): `65a9272053a15212d048e5e9` [próximo] — PP caminha em linha girando a cabeça
- **Marcha tandem com tarefa cognitiva** (Equilíbrio e prevenção de quedas): `65a9272053a15212d048e5ef` [próximo] — PP caminha em linha com tarefa cognitiva

### `kineti-foam-stand-supported` (5 exercícios · `lib: kineti` · props: `wobble, side`)

- **Equilíbrio em superfície instável com rotação cervical** (Equilíbrio e prevenção de quedas): `660a6144b08ac7518f1f7dae` [igual] — mão fica apoiada na cadeira; disco em vez de colchonete
- **Equilíbrio sobre almofada de espuma** (Equilíbrio e prevenção de quedas): `6613dd432d1659b1aabba238` [próximo] — PP estático sem as mãos; nós com rotação e mão na cadeira; `660a6144b08ac7518f1f7dad` [próximo] — PP solta a mão da parede e fica estático
- **Equilíbrio em pé sobre almofada com olhos fechados** (Equilíbrio e prevenção de quedas): `660a6144b08ac7518f1f7da6` [próximo] — PP estático de olhos fechados, sem apoio
- **Equilíbrio em pé sobre espuma com olhos fechados** (Equilíbrio e prevenção de quedas): `664744bf5c2c1f75d4d71d6c` [próximo] — PP estático de olhos fechados, sem apoio
- **Rotação cervical em pé sobre superfície instável** (Equilíbrio e prevenção de quedas): `660a6144b08ac7518f1f7dba` [igual] — mão fica apoiada na cadeira

### `kineti-short-arc-quad` (5 exercícios · `lib: kineti` · props: `roll`)

- **Extensão terminal de joelho com rolo** (Joelhos): `65a9272053a15212d048e7fa` [igual] — PP apoiada nos cotovelos; `65a9272053a15212d048e7fd` [igual] — rolo de toalha menor no PP
- **Fortalecimento de vasto medial com rolo** (Joelhos): `65b09dc54ad825d0304073d0` [igual] — PP com a outra perna dobrada
- **Isometria de quadríceps com rolo sob o joelho** (Joelhos): `65a9272053a15212d048e901` [próximo] — PP isometria sem elevar calcanhar; nosso eleva o pé
- **Extensão isométrica de joelho com rolo** (Joelhos): `65b09dc54ad825d03040723c` [próximo] — PP isometria com outra perna dobrada; nosso eleva o pé; `660a6145b08ac7518f1f7f16` [próximo] — PP isometria apoiado nos cotovelos, calcanhar fica no chão
- **Extensão terminal de joelho sentado com rolo** (Joelhos): `65a9272053a15212d048e7fb` [próximo] — PP sentado com pernas estendidas; nosso deitado

### `kineti-step-heel-drop` (5 exercícios · `lib: kineti` · props: `wall, step`)

- **Panturrilha no degrau** (Tornozelos e pés): `65b09dc54ad825d030407238` [próximo] — PP sem apoio na parede, mãos na cintura; `664744bf5c2c1f75d4d71da0` [igual]
- **Flexão plantar bilateral no degrau** (Tornozelos e pés): `660a6145b08ac7518f1f7f5b` [igual] — PP apoia numa cadeira em vez da parede
- **Panturrilha excêntrica no degrau** (Tornozelos e pés): `660a6144b08ac7518f1f7e56` [próximo] — PP desce com uma perna só (excêntrico unilateral)
- **Elevação de calcanhar no degrau** (Tornozelos e pés): `660a6144b08ac7518f1f7cb3` [próximo] — PP só eleva; calcanhar não desce abaixo do degrau
- **Elevação de calcanhar unilateral no degrau com dedos estendidos** (Tornozelos e pés): `660a6144b08ac7518f1f7cb4` [próximo] — PP unilateral com toalha sob os dedos

### `lying-arm-reach` (5 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Elevação de braços deitado (Flexão de ombro)** (Ombros e escápulas): `65b09dc54ad825d03040732d` [próximo] — PP bilateral, começa com braços ao lado do corpo (0-180°)
- **Flexão de ombro em supino** (Ombros e escápulas): `65b09dc54ad825d030407330` [próximo] — PP começa com braço ao lado do corpo, pernas esticadas
- **Flexão de ombro a 90 graus em supino** (Ombros e escápulas): `65a9272153a15212d048e92d` [próximo] — PP só vai de 0 a 90°; nosso de 90° até acima da cabeça
- **Elevação de braços em decúbito dorsal** (Ombros e escápulas): `65a9272053a15212d048e856` [próximo] — PP bilateral na maca com travesseiros, braços partem do lado do corpo
- **Flexão de ombro assistida em supino** (Ombros e escápulas): `65b09dc54ad825d030407334` [próximo] — PP assistida: mão boa segura o punho do braço afetado

### `shallow-split-squat` (5 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Afundo parcial estático** (Joelhos): `65a9272153a15212d048ea3a` [igual]
- **Afundo estático** (Joelhos): `65a9272153a15212d048ea3b` [próximo] — PP desce até o joelho de trás quase tocar o chão; `673c9258e10df73c8302d78d` [próximo] — PP desce até quase tocar o joelho, mãos no peito
- **Agachamento unilateral (Split Squat)** (Joelhos): `673c9258e10df73c8302d78e` [próximo] — PP desce até quase tocar o joelho; calcanhar de trás elevado
- **Afundo parcial** (Joelhos): `65b09dc54ad825d0304073e3` [igual]
- **Afundo** (Joelhos): `673c9258e10df73c8302d767` [próximo] — PP afundo profundo, mãos no peito; `673c9258e10df73c8302d768` [próximo] — PP afundo profundo, mãos no peito

### `wrist-extensor-stretch` (5 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Flexão passiva de punho sentado** (Cotovelos, punhos e mãos): `65b09dc54ad825d0304073df` [próximo] — PP sentado, cotovelo dobrado com braço à frente do corpo
- **Alongamento de extensores de punho em pé** (Cotovelos, punhos e mãos): `65b09dc54ad825d0304071f7` [igual]; `65a9272153a15212d048eadc` [igual]
- **Alongamento de pronadores do antebraço** (Cotovelos, punhos e mãos): `65b09dc54ad825d03040734a` [igual] — quadros PP não mostram o alongamento
- **Alongamento de extensores de punho sentado** (Cotovelos, punhos e mãos): `65b09dc54ad825d0304071f8` [próximo] — PP sentado na cadeira
- **Alongamento de extensores de punho na mesa** (Cotovelos, punhos e mãos): `664744bf5c2c1f75d4d71e47` [próximo] — PP apoia o dorso da mão na mesa e inclina o tronco

### `chair-cat-cow` (4 exercícios · `lib: deskbreak` · props: `chair`)

- **Báscula de pelve sentado** (Tronco e coluna): `65b09dc54ad825d0304072fb` [próximo] — nosso flexiona/estende tronco inteiro com grande amplitude; PP báscula sutil
- **Mobilização pélvica sentada** (Tronco e coluna): `660a6145b08ac7518f1f7f5f` [próximo] — nosso flexiona/estende tronco inteiro; PP báscula sutil, mãos nos joelhos
- **Báscula pélvica sentada** (Tronco e coluna): `660a6145b08ac7518f1f7f60` [próximo] — nosso flexiona/estende tronco inteiro; PP báscula sutil
- **Mobilização pélvica sentada (Báscula de quadril)** (Tronco e coluna): `664744bf5c2c1f75d4d71da3` [próximo] — PP mãos na cintura, báscula sutil; nosso grande amplitude de tronco

### `chair-neck-tilt` (4 exercícios · `lib: deskbreak` · props: `chair`)

- **Inclinação lateral da cabeça sentado** (Tronco e coluna): `65a9272053a15212d048e63d` [igual]
- **Alongamento lateral do pescoço sentado com auxílio da mão** (Tronco e coluna): `65a9272053a15212d048e63b` [próximo] — sem auxílio da mão puxando a cabeça
- **Alongamento de trapézio superior sentado** (Tronco e coluna): `65a9272053a15212d048e632` [próximo] — sem mão sobre a cabeça e sem segurar o assento
- **Fortalecimento de inclinação lateral cervical com faixa elástica** (Tronco e coluna): `660a6144b08ac7518f1f7e3d` [próximo] — sem faixa elástica (fortalecimento resistido)

### `chair-upper-back-stretch` (4 exercícios · `lib: deskbreak` · props: `chair`)

- **Alongamento da coluna torácica sentado** (Tronco e coluna): `65b09dc54ad825d03040731e` [próximo] — PP mãos entrelaçadas com braços à frente; o nosso abraça os ombros
- **Alongamento de romboides e trapézio sentado** (Tronco e coluna): `65a9272153a15212d048ea2f` [próximo] — PP mãos entrelaçadas entre os joelhos; o nosso abraça os ombros
- **Alongamento torácico sentado na cadeira** (Tronco e coluna): `660a61776a80d359d40dce74` [próximo] — PP braços estendidos à frente com mãos entrelaçadas
- **Alongamento de romboides e trapézio médio sentado com rotação** (Tronco e coluna): `65a9272053a15212d048e91d` [próximo] — PP braços à frente e acrescenta rotação de tronco

### `kineti-ball-plank-forearms` (4 exercícios · `lib: kineti` · props: `ballarms`)

- **Prancha frontal na bola suíça** (Tronco e coluna): `65a9272153a15212d048eaf9` [igual]
- **Prancha na bola suíça com movimentos circulares** (Tronco e coluna): `660a6144b08ac7518f1f7cc0` [próximo] — sem círculos com os braços na bola
- **Prancha sobre bola suíça com círculos** (Tronco e coluna): `65a9272153a15212d048e9fb` [próximo] — PP mãos na bola com braços estendidos e círculos
- **Prancha isométrica com pés na bola suíça** (Tronco e coluna): `65b09dc54ad825d0304072fc` [próximo] — PP pés na bola e antebraços no chão (apoio invertido)

### `kineti-band-pull-apart` (4 exercícios · `lib: kineti` · props: `bandhands`)

- **Crucifixo inverso com faixa elástica em pé** (Ombros e escápulas): `660a6144b08ac7518f1f7c9d` [igual] — quadros do PP mostram mãos baixas; texto descreve braços na altura do peito; `664744bf5c2c1f75d4d71da1` [igual]
- **Crucifixo inverso com faixa elástica** (Ombros e escápulas): `660a6144b08ac7518f1f7cce` [igual] — quadros do PP mostram mãos baixas; texto descreve braços na altura do peito
- **Abdução horizontal de ombros com faixa elástica em pé** (Ombros e escápulas): `660a6144b08ac7518f1f7e9b` [próximo] — PP faixa presa à frente, não entre as mãos
- **Abdução horizontal de ombro com faixa elástica** (Ombros e escápulas): `660a6145b08ac7518f1f8045` [próximo] — PP unilateral com a faixa presa sob o pé

### `kineti-chair-prayer-stretch` (4 exercícios · `lib: kineti` · props: `chair`)

- **Alongamento de extensão de punho (posição de oração)** (Cotovelos, punhos e mãos): `660a6145b08ac7518f1f818e` [próximo] — mãos sobrepostas na horizontal, sem palmas unidas com dedos para cima
- **Alongamento de punho em posição de prece (sentado)** (Cotovelos, punhos e mãos): `65b09dc54ad825d0304073da` [próximo] — mãos sobrepostas na horizontal, sem palmas unidas com dedos para cima
- **Alongamento de punho em posição de prece** (Cotovelos, punhos e mãos): `660a61776a80d359d40dce8d` [próximo] — mãos sobrepostas na horizontal, sem palmas unidas com dedos para cima
- **Alongamento de punho (flexão passiva)** (Cotovelos, punhos e mãos): `660a61776a80d359d40dcf03` [removido] — PP une o dorso das mãos, dedos para baixo (flexão de punho)

### `kineti-gastroc-ball-wall-isometric` (4 exercícios · `lib: kineti` · props: `wallpress-fR-F`)

- **Fortalecimento isométrico de panturrilha com bola** (Tornozelos e pés): `660a6144b08ac7518f1f7e7a` [igual] — perna oposta estendida (PP flexionada)
- **Fortalecimento isométrico de panturrilha sentado com pés na parede** (Tornozelos e pés): `660a6144b08ac7518f1f7e7b` [próximo] — sem bola, ambos os pés direto na parede
- **Fortalecimento isométrico de panturrilha sentado contra a parede** (Tornozelos e pés): `664744bf5c2c1f75d4d71d8d` [próximo] — sem bola, ambos os pés direto na parede
- **Isometria de panturrilha com bola na parede** (Tornozelos e pés): `664744bf5c2c1f75d4d71d8c` [igual] — perna oposta estendida (PP flexionada); bola maior

### `kineti-indoor-walking` (4 exercícios · `lib: kineti` · props: `walk`)

- **Caminhada normal** (Marcha e capacidade funcional): `664744bf5c2c1f75d4d71e3a` [igual] — PP começa parado em pé; o nosso começa no meio do passo
- **Caminhada com Balanço de Braços Exagerado** (Marcha e capacidade funcional): `65a9272053a15212d048e61a` [próximo] — PP com balanço de braços exagerado; o nosso é normal
- **Caminhada com contagem regressiva** (Marcha e capacidade funcional): `65a9272053a15212d048e6d5` [igual] — contagem em voz alta não é visível
- **Caminhada com rotação de cabeça** (Marcha e capacidade funcional): `65a9272053a15212d048e620` [removido] — PP vira a cabeça para os lados enquanto anda

### `kineti-seated-knee-extension` (4 exercícios · `lib: kineti` · props: `chair`)

- **Extensão de joelho sentado** (Joelhos): `65a9272053a15212d048e7ff` [próximo] — PP sentado na beira da maca, pés suspensos
- **Flexão e extensão de joelho sentado** (Joelhos): `65a9272053a15212d048e810` [próximo] — PP alterna flexão máxima e extensão, pés suspensos
- **Extensão de joelho em cadeira alta** (Joelhos): `65b09dc54ad825d0304072e8` [próximo] — PP na beira da maca alta, pés suspensos
- **Extensão de joelho sentado com resistência** (Joelhos): `65a9272053a15212d048e833` [próximo] — PP tornozelos cruzados, perna de cima resiste, toalha entre coxas

### `kineti-side-lying-external-rotation` (4 exercícios · `lib: kineti` · props: `nenhum`)

- **Rotação externa de ombro em decúbito lateral** (Ombros e escápulas): `65a9272153a15212d048e938` [igual] — Kineti com pernas estendidas
- **Rotação externa de ombro em decúbito lateral com toalha** (Ombros e escápulas): `65a9272153a15212d048e93c` [próximo] — sem toalha entre cotovelo e tronco; pernas estendidas
- **Rotação externa de ombro isométrica com halter em decúbito lateral** (Ombros e escápulas): `65a9272153a15212d048e93b` [próximo] — sem halter nem pausa isométrica; PP coloca peso com outra mão
- **Rotação externa de ombro excêntrica em decúbito lateral** (Ombros e escápulas): `65a9272153a15212d048e93d` [próximo] — sem subida assistida pela outra mão nem descida lenta excêntrica

### `kineti-side-plank` (4 exercícios · `lib: kineti` · props: `nenhum`)

- **Prancha lateral isométrica** (Tronco e coluna): `673c9258e10df73c8302d7e5` [próximo] — PP estática com a mão de cima no quadril; o nosso eleva o braço de cima (o texto diz antebraço, mas o vídeo do PP é com braço estendido como o nosso)
- **Prancha lateral em estrela** (Tronco e coluna): `65a9272153a15212d048e9fc` [removido] — estrela: apoio no antebraço e eleva braço e perna de cima
- **Prancha lateral com pés elevados no step** (Tronco e coluna): `660a6145b08ac7518f1f80ab` [removido] — pés sobre um step e o quadril sobe e desce
- **Prancha lateral com troca de lado** (Tronco e coluna): `65a9272153a15212d048e9f9` [removido] — gira e troca o braço de apoio

### `kineti-single-calf-raise-supported` (4 exercícios · `lib: kineti` · props: `support`)

- **Panturrilha unilateral em pé** (Tornozelos e pés): `65b09dc54ad825d030407249` [igual] — PP sem apoio das mãos
- **Flexão plantar excêntrica unilateral com apoio** (Tornozelos e pés): `660a6144b08ac7518f1f7d86` [próximo] — PP sobe com os dois pés, desce lento com um
- **Flexão plantar excêntrica unilateral em pé com apoio** (Tornozelos e pés): `660a6145b08ac7518f1f80d9` [próximo] — PP sobe com os dois pés, desce lento com um
- **Elevação de calcanhar unilateral (Panturrilha)** (Tornozelos e pés): `660a61776a80d359d40dce3a` [igual] — PP apoia na parede, ritmo rápido

### `kineti-squat-dumbbells` (4 exercícios · `lib: kineti` · props: `dumbbell`)

- **Agachamento profundo com halteres e braços elevados** (Joelhos): `664744bf5c2c1f75d4d71d7a` [próximo] — PP com braços elevados à frente e agachamento profundo
- **Agachamento profundo com halteres** (Joelhos): `664744bf5c2c1f75d4d71d7b` [próximo] — PP agacha mais fundo (máximo)
- **Agachamento com halteres e braços elevados** (Joelhos): `664744bf5c2c1f75d4d71e26` [próximo] — PP com halteres elevados à frente na altura dos ombros
- **Agachamento com halteres** (Joelhos): `660a6144b08ac7518f1f7e54` [igual]

### `kineti-stick-abduction-aarom` (4 exercícios · `lib: kineti` · props: `stickend-hR-hL`)

- **Abdução de ombro assistida com bastão** (Ombros e escápulas): `65b09dc54ad825d030407320` [igual]
- **Abdução de ombro assistida com bastão (palma para frente)** (Ombros e escápulas): `65a9272153a15212d048e954` [próximo] — PP amplitude bem menor (~45°), bastão baixo
- **Abdução de ombro assistida com bastão (palma para trás)** (Ombros e escápulas): `65a9272153a15212d048e957` [próximo] — PP bilateral, pegada larga palmas para trás, amplitude pequena
- **Abdução de ombro assistida com bastão e descida controlada** (Ombros e escápulas): `65a9272153a15212d048e958` [próximo] — PP solta o bastão no topo e desce o braço sozinho

### `kineti-supine-quad-set-ball` (4 exercícios · `lib: kineti` · props: `pball-t-kR0`)

- **Fortalecimento de quadríceps estático com bola** (Joelhos): `65b09dc54ad825d030407340` [igual]
- **Isometria de quadríceps em supino** (Joelhos): `660a6144b08ac7518f1f7ccd` [próximo] — PP sem bola, joelho pressiona a maca
- **Extensão terminal de joelho com apoio no calcanhar** (Joelhos): `65a9272053a15212d048e7f6` [próximo] — rolo sob o calcanhar em vez de bola atrás do joelho
- **Adução isométrica com rolo entre os joelhos** (Joelhos): `65b09dc54ad825d030407342` [removido] — adução de quadril apertando rolo entre joelhos, não isometria de quadríceps

### `kineti-wall-ball-squat` (4 exercícios · `lib: kineti` · props: `wallball`)

- **Agachamento na parede com bola suíça e braços à frente** (Joelhos): `660a6144b08ac7518f1f7ce0` [igual] — quadros do PP não mostram a descida; texto igual
- **Agachamento na parede com bola suíça** (Joelhos): `660a6144b08ac7518f1f7ce2` [próximo] — PP com mãos na cintura; `664744bf5c2c1f75d4d71e3f` [próximo] — PP com mãos na cintura
- **Agachamento na parede com bola** (Joelhos): `660a6145b08ac7518f1f811f` [igual]; `660a6145b08ac7518f1f811e` [próximo] — PP sem bola suíça; costas na parede e bola entre os joelhos
- **Agachamento na parede com bola suíça e adução** (Joelhos): `660a6144b08ac7518f1f7ce4` [próximo] — PP aperta bola pequena entre os joelhos; mãos na cintura

### `mini-squat` (4 exercícios · `lib: kineti` · props: `nenhum`)

- **Mini agachamento com braços à frente** (Joelhos): `65b09dc54ad825d030407201` [próximo] — PP com braços na altura dos ombros e cadeira atrás; o nosso com braços mais baixos e sem cadeira
- **Agachamento livre com braços à frente** (Joelhos): `65a9272053a15212d048e6fe` [próximo] — PP com braços na altura dos ombros e um pouco mais fundo
- **Mini agachamento em pé** (Joelhos): `65a9272053a15212d048e840` [próximo] — PP com mãos na cintura
- **Agachamento livre** (Joelhos): `673c9258e10df73c8302d78f` [removido] — agachamento completo com mãos unidas no peito

### `supine-twist` (4 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Rotação de tronco inferior em decúbito dorsal** (Tronco e coluna): `65a9272153a15212d048ea1d` [igual]
- **Rotação de tronco inferior** (Tronco e coluna): `65a9272153a15212d048ea23` [igual]
- **Rotação de tronco deitado** (Tronco e coluna): `65a9272153a15212d048ea03` [igual] — PP com mãos no abdômen e travesseiro
- **Rotação de tronco com joelhos flexionados** (Tronco e coluna): `673c9258e10df73c8302d7c6` [próximo] — PP com pernas elevadas a 90° (sem pés no chão)

### `wrist-circles` (4 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Circundução de punho em pé** (Cotovelos, punhos e mãos): `65a9272153a15212d048eb13` [igual] — PP um punho por vez
- **Circundução de punho com apoio manual** (Cotovelos, punhos e mãos): `65b09dc54ad825d0304073d7` [próximo] — PP mão oposta estabiliza o antebraço; nosso sem apoio
- **Mobilização de punho em oito com mãos entrelaçadas** (Cotovelos, punhos e mãos): `65b09dc54ad825d0304073dc` [próximo] — PP mãos entrelaçadas desenhando oito; nosso círculos separados
- **Mobilização de punhos em oito com mãos entrelaçadas** (Cotovelos, punhos e mãos): `660a6145b08ac7518f1f818f` [próximo] — PP mãos entrelaçadas em oito com extensão de cotovelos

### `chair-neck-nod` (3 exercícios · `lib: deskbreak` · props: `chair`)

- **Mobilização cervical vertical sentado** (Tronco e coluna): `65a9272153a15212d048eaf4` [igual] — extensão discreta no nosso
- **Extensão cervical sentado** (Tronco e coluna): `65a9272053a15212d048e633` [próximo] — PP só extensão (olhar para o teto); nosso enfatiza flexão
- **Extensão cervical sentada com faixa elástica** (Tronco e coluna): `660a6144b08ac7518f1f7e33` [próximo] — sem faixa elástica; PP só extensão resistida

### `external-rotation` (3 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Rotação externa de ombro com retração escapular em pé** (Ombros e escápulas): `65a9272153a15212d048eadb` [igual] — PP soma retração escapular no fim, palmas para cima
- **Rotação interna e externa de ombro em pé** (Ombros e escápulas): `65a9272153a15212d048e9de` [próximo] — PP unilateral, alterna rotação externa e interna
- **Rotação externa de ombro sentado com faixa elástica e auxílio** (Ombros e escápulas): `664744bf5c2c1f75d4d71e0c` [próximo] — PP sentado, com faixa elástica segurada por assistente

### `floor-ankle-circles` (3 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Alfabeto com o tornozelo sentado** (Tornozelos e pés): `65a9272053a15212d048e4f3` [igual] — PP desenha o alfabeto, na maca; nosso círculos
- **Alfabeto com o tornozelo (sentado)** (Tornozelos e pés): `660a61776a80d359d40dce47` [igual] — PP alfabeto, uma perna com rolo sob o tornozelo, outra dobrada
- **Circundução passiva do tornozelo sentado** (Tornozelos e pés): `65a9272053a15212d048e525` [próximo] — PP passivo com a mão, tornozelo cruzado sobre a coxa oposta

### `kineti-ball-supine-plank-leg-extension` (3 exercícios · `lib: kineti` · props: `ballback`)

- **Ponte estabilizadora na bola com elevação de perna** (Quadril e glúteos): `65b09dc54ad825d030407344` [igual] — PP eleva mais a perna; nossos braços ao teto
- **Ponte na bola com elevação de uma perna** (Quadril e glúteos): `664744bf5c2c1f75d4d71e27` [próximo] — PP parte sentado no chão e sobe o quadril a cada rep
- **Ponte na bola suíça com extensão de perna** (Quadril e glúteos): `660a6145b08ac7518f1f80c8` [igual] — braços ao teto

### `kineti-chair-levator-stretch` (3 exercícios · `lib: kineti` · props: `chair`)

- **Alongamento do levantador da escápula sentado** (Ombros e escápulas): `660a6145b08ac7518f1f7f2a` [próximo] — sem a outra mão sobre a cabeça puxando
- **Alongamento de trapézio superior e levantador da escápula sentado** (Ombros e escápulas): `660a6145b08ac7518f1f8107` [próximo] — sem mão na cabeça; mão atrás das costas, não no assento
- **Alongamento de trapézio e elevador da escápula sentado com rotação gradual** (Ombros e escápulas): `660a6145b08ac7518f1f8108` [próximo] — sem mão na cabeça; sem os três ângulos de rotação

### `kineti-chair-neck-isometric-forehead` (3 exercícios · `lib: kineti` · props: `chair`)

- **Isometria de flexão cervical sentado** (Ombros e escápulas): `65a9272053a15212d048e63e` [igual]
- **Isometria cervical (série de fortalecimento)** (Ombros e escápulas): `65a9272053a15212d048e642` [próximo] — só resistência na testa; PP série com mão em várias direções
- **Fortalecimento isométrico de rotação cervical sentado** (Ombros e escápulas): `660a6144b08ac7518f1f7e3c` [removido] — PP isometria de rotação com mão na lateral da cabeça

### `kineti-crunch-reach-alternating` (3 exercícios · `lib: kineti` · props: `nenhum`)

- **Abdominal crunch com alcance alternado** (Tronco e coluna): `65a9272053a15212d048e6f7` [próximo] — PP braços esticados ao teto; nosso alcance cruzado à frente
- **Abdominal toque no calcanhar** (Tronco e coluna): `673c9258e10df73c8302d75c` [removido] — PP flexão lateral tocando calcanhar; nosso crunch com rotação cruzada
- **Toque alternado nos calcanhares** (Tronco e coluna): `673c9258e10df73c8302d7c2` [removido] — PP flexão lateral tocando calcanhar; nosso crunch com rotação cruzada

### `kineti-long-sit-quad-set` (3 exercícios · `lib: kineti` · props: `nenhum`)

- **Isometria de quadríceps sentado** (Joelhos): `65a9272053a15212d048e819` [igual] — PP outra perna dobrada, sobre a maca; `65b09dc54ad825d030407304` [igual]; `65a9272053a15212d048e814` [igual]
- **Extensão terminal de joelho sentado** (Joelhos): `65a9272053a15212d048e82e` [próximo] — PP toalha enrolada sob o calcanhar; nosso sem toalha
- **Extensão passiva de joelho sentado** (Joelhos): `65a9272053a15212d048e839` [próximo] — PP alongamento passivo com toalha no calcanhar; nosso contração ativa

### `kineti-seated-elbow-curl-dumbbell` (3 exercícios · `lib: kineti` · props: `chair, dumbbell`)

- **Flexão de cotovelo com halter sentado** (Cotovelos, punhos e mãos): `660a6144b08ac7518f1f7c9e` [próximo] — PP braço apoiado na mesa, unilateral; nosso sem apoio
- **Rosca martelo sentado com halter** (Cotovelos, punhos e mãos): `664744bf5c2c1f75d4d71d7f` [próximo] — PP pegada neutra (martelo), antebraço na mesa
- **Flexão de cotovelo com antebraço apoiado e palma para baixo** (Cotovelos, punhos e mãos): `664744bf5c2c1f75d4d71da7` [próximo] — PP palma para baixo com antebraço apoiado na mesa

### `kineti-single-leg-mini-squat` (3 exercícios · `lib: kineti` · props: `nenhum`)

- **Mini agachamento unilateral** (Joelhos): `65a9272053a15212d048e845` [igual] — braços cruzados vs mãos na cintura
- **Agachamento unipodal com halteres (45 graus)** (Joelhos): `660a61776a80d359d40dce85` [próximo] — sem halteres nas mãos
- **Agachamento unilateral com calcanhar elevado e descida rápida** (Joelhos): `65a9272053a15212d048e846` [próximo] — sem calço no calcanhar nem cadeira; descida menor que 90°

### `kineti-supine-chest-opener` (3 exercícios · `lib: kineti` · props: `nenhum`)

- **Alongamento peitoral e extensão torácica sobre rolo** (Ombros e escápulas): `65a9272153a15212d048e9f0` [próximo] — sem rolo longitudinal; nosso joelhos dobrados
- **Alongamento de peitoral com rolo na coluna torácica** (Ombros e escápulas): `65b09dc54ad825d030407352` [próximo] — sem toalha transversal; nosso joelhos dobrados
- **Extensão torácica e alongamento de peitoral no rolo** (Ombros e escápulas): `660a6145b08ac7518f1f80ea` [próximo] — sem rolo de espuma sob a torácica

### `kineti-supine-knee-fall-out` (3 exercícios · `lib: kineti` · props: `nenhum`)

- **Queda lateral do joelho para estabilização pélvica** (Quadril e glúteos): `65a9272053a15212d048e700` [igual]
- **Abdução de quadril em supino com elástico e equilíbrio de objeto** (Quadril e glúteos): `65a9272053a15212d048e816` [próximo] — sem elástico nos joelhos e copo no joelho oposto
- **Estabilização de tronco com queda lateral do joelho e copo** (Quadril e glúteos): `65a9272153a15212d048eaf0` [próximo] — sem copo no joelho; PP braços cruzados no peito

### `kineti-supine-pullover-dumbbell` (3 exercícios · `lib: kineti` · props: `bed, dumbbell`)

- **Pullover com halter em decúbito dorsal** (Ombros e escápulas): `65a9272053a15212d048e90d` [igual] — PP segura um halter com as duas mãos
- **Pulôver unilateral em supino com halter** (Ombros e escápulas): `65a9272153a15212d048ea2d` [próximo] — PP unilateral; quadros mostram elevação do lado do corpo até a vertical
- **Flexão de ombro a 90° com halter em supino** (Ombros e escápulas): `664744bf5c2c1f75d4d71e12` [próximo] — PP unilateral, eleva do lado do corpo até a vertical (0–90°), não vai atrás da cabeça

### `kineti-wall-slide-flexion` (3 exercícios · `lib: kineti` · props: `wall`)

- **Deslizamento na parede com toalha (flexão de ombro)** (Ombros e escápulas): `660a6145b08ac7518f1f811b` [igual] — sem toalha
- **Escada de dedos na parede (flexão)** (Ombros e escápulas): `664744bf5c2c1f75d4d71d83` [igual] — PP escala com dedos e aproxima tronco da parede
- **Deslizamento lateral do braço na parede** (Ombros e escápulas): `660a61776a80d359d40dce9e` [removido] — PP de lado para parede (abdução/plano lateral); nosso flexão de frente

### `kineti-wall-soleus-stretch` (3 exercícios · `lib: kineti` · props: `wall`)

- **Alongamento do sóleo em pé com apoio na parede** (Tornozelos e pés): `664744bf5c2c1f75d4d71e21` [próximo] — PP flexiona o joelho de trás (sóleo); o nosso mantém a perna de trás esticada
- **Alongamento de sóleo em pé com apoio na parede** (Tornozelos e pés): `660a6145b08ac7518f1f80ba` [próximo] — PP passo curto com os dois joelhos flexionados; o nosso perna de trás esticada
- **Alongamento de sóleo em pé com apoio** (Tornozelos e pés): `65a9272053a15212d048e51a` [próximo] — PP apoia na cadeira e flexiona os joelhos; o nosso na parede, perna esticada

### `kineti-weight-shift-side-supported` (3 exercícios · `lib: kineti` · props: `support`)

- **Transferência lateral de peso com apoio frontal** (Equilíbrio e prevenção de quedas): `664744bf5c2c1f75d4d71e41` [próximo] — PP no vídeo sem apoio das mãos (maca ao lado)
- **Transferência de peso lateral em pé** (Equilíbrio e prevenção de quedas): `660a6145b08ac7518f1f8120` [próximo] — PP no vídeo sem apoio das mãos; deslocamento sutil
- **Deslocamento lateral de peso sentado** (Equilíbrio e prevenção de quedas): `664744bf5c2c1f75d4d71d96` [removido] — PP sentado na cadeira erguendo um glúteo; nosso em pé

### `plank-to-down-dog-flow` (3 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Alongamento Dinâmico de Cadeias Anterior e Posterior** (Tronco e coluna): `664744bf5c2c1f75d4d71d9a` [próximo] — PP passa por cobra (extensão de coluna) antes do V; nosso só prancha-V
- **Transição de Cão Olhando para Baixo para Cão Olhando para Cima** (Tronco e coluna): `660a6144b08ac7518f1f7cab` [próximo] — PP alterna V invertido e cão olhando para cima; nosso sem extensão de coluna
- **Flexão Hindu** (Tronco e coluna): `673c9258e10df73c8302d775` [próximo] — PP mergulho com flexão de cotovelos até cobra; nosso só prancha-V, pés saem do chão

### `posture-reset` (3 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Encontrando a postura neutra em pé** (Tronco e coluna): `65a9272053a15212d048e859` [próximo] — PP inclui báscula pélvica com mãos na cintura
- **Correção Postural Sentada** (Tronco e coluna): `65b09dc54ad825d0304072ff` [próximo] — PP sentado na cadeira, mãos nas coxas
- **Correção postural sentada** (Tronco e coluna): `664744bf5c2c1f75d4d71e1b` [próximo] — PP sentado na cadeira, sai do desleixo para postura ereta

### `reverse-lunge-knee-drive` (3 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Afundo reverso com elevação de joelho** (Marcha e capacidade funcional): `673c9258e10df73c8302d7c4` [próximo] — afundo raso, quadril quase não desce
- **Afundo com elevação de joelho** (Marcha e capacidade funcional): `673c9258e10df73c8302d7de` [próximo] — afundo raso, quadril quase não desce
- **Afundo reverso com chute frontal** (Marcha e capacidade funcional): `673c9258e10df73c8302d7df` [próximo] — PP chute frontal com perna estendida; nosso eleva joelho; afundo raso; `673c9258e10df73c8302d762` [próximo] — PP chute frontal com perna estendida; nosso eleva joelho; afundo raso

### `seated-back-extension` (3 exercícios · `lib: deskbreak` · props: `chair`)

- **Extensão torácica na cadeira com mãos na nuca** (Tronco e coluna): `65a9272153a15212d048e9ed` [igual]; `660a6145b08ac7518f1f80e9` [igual]
- **Extensão torácica sentado** (Tronco e coluna): `65a9272153a15212d048eb0e` [próximo] — PP braços cruzados no peito; nosso mãos na nuca
- **Aproximação e afastamento de cotovelos sentado** (Tronco e coluna): `65a9272053a15212d048e857` [removido] — PP aproxima/afasta cotovelos (ombros); nosso extensão torácica

### `side-lying-leg-lift` (3 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Abdução de quadril em decúbito lateral** (Quadril e glúteos): `673c9258e10df73c8302d7e4` [igual] — PP com perna de baixo esticada e amplitude maior; `65a9272053a15212d048e7f1` [igual] — PP na maca; `65b09dc54ad825d03040724e` [igual] — PP na maca com travesseiro, pernas esticadas; `65b09dc54ad825d030407338` [igual]
- **Elevação lateral de pernas unidas** (Quadril e glúteos): `65a9272053a15212d048e914` [próximo] — PP eleva as duas pernas unidas
- **Abdução de quadril deitado com rotação externa** (Quadril e glúteos): `65b09dc54ad825d030407337` [igual] — PP com perna de cima rodada para fora

### `skater-step-no-hop` (3 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Patinador** (Marcha e capacidade funcional): `673c9258e10df73c8302d7bd` [próximo] — PP com salto e inclinação do tronco; o nosso sem salto
- **Salto lateral (Skater)** (Marcha e capacidade funcional): `673c9258e10df73c8302d7d5` [próximo] — PP com salto lateral; o nosso sem salto
- **Pêndulo lateral alternado com salto** (Marcha e capacidade funcional): `673c9258e10df73c8302d7d8` [próximo] — PP com pequeno salto, mãos unidas no peito, perna balança ao lado

### `slow-bicycle-legs` (3 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Bicicleta no ar** (Tronco e coluna): `65a9272053a15212d048e745` [igual]
- **Bicicleta no ar (supino)** (Tronco e coluna): `65a9272053a15212d048e6fd` [igual] — PP com braços cruzados sobre o peito
- **Abdominal bicicleta** (Tronco e coluna): `673c9258e10df73c8302d76c` [próximo] — PP com tronco elevado e rotação, cotovelo ao joelho oposto

### `supine-marching` (3 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Marcha deitada com joelhos dobrados** (Tronco e coluna): `65a9272053a15212d048e706` [igual] — PP com travesseiros elevando o tronco; elevação menor
- **Marcha deitada com ativação abdominal** (Tronco e coluna): `65a9272053a15212d048e4d6` [igual] — PP com mãos no quadril
- **Estabilização lombar no rolo de espuma em supino** (Tronco e coluna): `660a6145b08ac7518f1f7f2e` [próximo] — PP deitado sobre rolo de espuma, estende parcialmente o joelho

### `arms-back-chest-stretch` (2 exercícios · `lib: deskbreak` · props: `wallat-hR-R`)

- **Alongamento de peitoral maior (fibras médias) na parede** (Ombros e escápulas): `660a6145b08ac7518f1f7f4c` [próximo] — PP antebraço na parede a 90° e gira tronco; nosso braço livre estendido
- **Alongamento de peitoral maior na parede** (Ombros e escápulas): `660a6145b08ac7518f1f7f4d` [próximo] — PP mão apoiada na parede e gira tronco; nosso sem parede

### `chair-ankle-pumps` (2 exercícios · `lib: deskbreak` · props: `chair`)

- **Mobilização de tornozelo sentado com perna estendida** (Tornozelos e pés): `65a9272053a15212d048e509` [igual] — PP uma perna só
- **Dorsiflexão de tornozelo sentado com pernas estendidas** (Tornozelos e pés): `65b09dc54ad825d030407208` [próximo] — PP sentado na maca com pernas estendidas apoiadas

### `chair-figure-four` (2 exercícios · `lib: deskbreak` · props: `chair`)

- **Alongamento de piriforme sentado (posição de 4)** (Quadril e glúteos): `65a9272053a15212d048e732` [igual]
- **Alongamento da fáscia plantar sentado** (Quadril e glúteos): `65a9272053a15212d048e518` [removido] — PP puxa os dedos do pé (fáscia plantar); nosso inclina tronco (piriforme)

### `chair-shoulder-press` (2 exercícios · `lib: deskbreak` · props: `chair, dumbbell`)

- **Desenvolvimento de ombro unilateral sentado com halter** (Ombros e escápulas): `660a6145b08ac7518f1f8042` [próximo] — bilateral; PP unilateral
- **Rosca martelo com desenvolvimento sentado** (Ombros e escápulas): `660a6144b08ac7518f1f7ca1` [próximo] — sem a rosca martelo; começa com halteres no ombro

### `kineti-ball-seated-band-er` (2 exercícios · `lib: kineti` · props: `swissseat, band-hL-hR`)

- **Rotação externa de ombro com elástico na bola suíça** (Ombros e escápulas): `660a61776a80d359d40dce7a` [igual]
- **Rotação externa de ombro sentado na bola suíça** (Ombros e escápulas): `660a6145b08ac7518f1f8025` [próximo] — PP unilateral com toalha sob o braço, sem elástico

### `kineti-ball-seated-lift-ball` (2 exercícios · `lib: kineti` · props: `swissseat, heldball`)

- **Estabilização de tronco na bola suíça com elevação de braços** (Tronco e coluna): `660a6145b08ac7518f1f7f39` [igual]
- **Extensão de tronco com elevação de bola suíça sentado** (Tronco e coluna): `65a9272153a15212d048ea02` [próximo] — PP sentado na maca erguendo bola suíça grande

### `kineti-band-shoulder-extension` (2 exercícios · `lib: kineti` · props: `bandanchor`)

- **Extensão de ombro com faixa elástica em pé** (Ombros e escápulas): `660a6145b08ac7518f1f801b` [igual] — PP unilateral; `660a6145b08ac7518f1f801c` [igual] — PP unilateral, parte com a mão mais baixa; `660a6145b08ac7518f1f8022` [próximo] — PP faixa entre as mãos à frente das coxas, sem ancoragem; amplitude pequena
- **Extensão de ombro com faixa elástica** (Ombros e escápulas): `664744bf5c2c1f75d4d71e0a` [próximo] — PP unilateral, pisa na faixa e parte do braço ao lado do corpo

### `kineti-band-shoulder-external-rotation` (2 exercícios · `lib: kineti` · props: `band-hL-R`)

- **Rotação externa de ombro com elástico (fase excêntrica)** (Ombros e escápulas): `660a6145b08ac7518f1f8028` [próximo] — PP a outra mão ajuda na ida; foco na volta lenta (excêntrica)
- **Rotação externa de ombro com elástico** (Ombros e escápulas): `660a6145b08ac7518f1f802d` [próximo] — PP bilateral com faixa entre as mãos, sem ancoragem

### `kineti-band-terminal-knee-ext` (2 exercícios · `lib: kineti` · props: `band-kR-F`)

- **Extensão terminal de joelho com elástico em pé** (Joelhos): `660a6145b08ac7518f1f7f1d` [próximo] — PP faz mini-agachamento bilateral; nosso quase sem flexão
- **Extensão terminal de joelho em pé com faixa elástica** (Joelhos): `660a6145b08ac7518f1f7f20` [próximo] — PP em passada com miniband nos joelhos; nosso pés paralelos e âncora

### `kineti-chair-hip-flexion-isometric` (2 exercícios · `lib: kineti` · props: `chair`)

- **Flexão isométrica de quadril sentado** (Quadril e glúteos): `65b09dc54ad825d0304072df` [próximo] — mãos pairam à frente do joelho, sem resistir sobre a coxa; `65b09dc54ad825d030407265` [próximo] — PP na beira da maca, pés suspensos; nossas mãos não tocam a coxa
- **Isometria de flexão de quadril sentado** (Quadril e glúteos): `664744bf5c2c1f75d4d71da5` [próximo] — mãos pairam à frente do joelho; PP uma mão no joelho

### `kineti-chair-hip-hike` (2 exercícios · `lib: kineti` · props: `chair, table`)

- **Elevação pélvica sentada** (Tronco e coluna): `660a6144b08ac7518f1f7cb6` [próximo] — sem mesa/apoio dos braços; elevação pélvica pouco visível
- **Transferência lateral de peso sentado** (Tronco e coluna): `660a6145b08ac7518f1f7f27` [próximo] — sem mesa lateral de apoio; transferência de peso pouco visível

### `kineti-chair-shoulder-rotation-90-supported` (2 exercícios · `lib: kineti` · props: `chair, pillow`)

- **Rotação externa de ombro sentado com apoio lateral** (Ombros e escápulas): `660a6145b08ac7518f1f8033` [próximo] — nosso faz também rotação interna para baixo; PP só externa até a vertical
- **Fortalecimento de rotação externa de ombro com elástico (braço apoiado)** (Ombros e escápulas): `660a6145b08ac7518f1f802e` [próximo] — sem elástico; nosso inclui rotação interna para baixo

### `kineti-inversion-ball-wall-isometric` (2 exercícios · `lib: kineti` · props: `wallpress-fR-L`)

- **Inversão de tornozelo isométrica com bola** (Tornozelos e pés): `660a6144b08ac7518f1f7d7a` [igual] — PP encostada na parede com perna oposta flexionada
- **Inversão de tornozelo isométrica (sentado)** (Tornozelos e pés): `660a6144b08ac7518f1f7d7b` [próximo] — resistência com faixa elástica em vez de bola na parede

### `kineti-long-arm-crunch` (2 exercícios · `lib: kineti` · props: `nenhum`)

- **Abdominal com braços estendidos** (Tronco e coluna): `673c9258e10df73c8302d77d` [igual]
- **Abdominal supra com braços e pernas estendidos** (Tronco e coluna): `65a9272153a15212d048ea31` [próximo] — PP pernas estendidas e braços à frente; nosso joelhos dobrados, braços acima

### `kineti-long-sit-band-eversion` (2 exercícios · `lib: kineti` · props: `band-fL-fR`)

- **Eversão bilateral de tornozelo com elástico sentado** (Tornozelos e pés): `660a61776a80d359d40dce61` [igual] — amplitude de eversão pequena no nosso
- **Eversão de tornozelo com elástico sentado** (Tornozelos e pés): `660a6145b08ac7518f1f7f70` [próximo] — PP unilateral com faixa ancorada lateralmente; nosso bilateral

### `kineti-prone-hip-rotation` (2 exercícios · `lib: kineti` · props: `nenhum`)

- **Rotação interna e externa de quadril em prono** (Quadril e glúteos): `65b09dc54ad825d030407254` [igual]; `65a9272053a15212d048e7dd` [igual]
- **Rotação externa de quadril com faixa em prono** (Quadril e glúteos): `65a9272053a15212d048e72c` [próximo] — PP faixa no tornozelo puxada pela mão; nosso sem faixa

### `kineti-prone-on-elbows-protraction` (2 exercícios · `lib: kineti` · props: `nenhum`)

- **Mobilização escapular em prono sobre cotovelos** (Ombros e escápulas): `65a9272053a15212d048e900` [próximo] — nosso em prancha com quadril elevado; PP quadril apoiado no chão
- **Protração escapular em prono** (Ombros e escápulas): `65a9272053a15212d048e916` [próximo] — nosso em prancha com quadril elevado; PP deitado sobre antebraços

### `kineti-soleus-ball-wall-isometric` (2 exercícios · `lib: kineti` · props: `wallpress-fR-F`)

- **Fortalecimento isométrico de sóleo com bola** (Tornozelos e pés): `660a6145b08ac7518f1f80b7` [igual] — perna oposta estendida (PP flexionada)
- **Fortalecimento isométrico de sóleo sentado** (Tornozelos e pés): `660a6145b08ac7518f1f80b8` [próximo] — sem bola; joelhos mais fletidos, antepés direto na parede

### `kineti-squat-jumps` (2 exercícios · `lib: kineti` · props: `nenhum`)

- **Agachamento com salto** (Joelhos): `673c9258e10df73c8302d7e8` [próximo] — braços livres; PP mãos na nuca; salto pouco visível; `673c9258e10df73c8302d779` [próximo] — braços livres; PP mãos na cintura; salto pouco visível; `673c9258e10df73c8302d777` [próximo] — braços livres; PP mãos na nuca; salto pouco visível
- **Agachamento com salto e mãos na nuca** (Joelhos): `673c9258e10df73c8302d7dc` [próximo] — braços livres; PP mãos na nuca; salto pouco visível

### `kineti-squat-knee-ball` (2 exercícios · `lib: kineti` · props: `ball`)

- **Agachamento parcial com bola entre os joelhos** (Quadril e glúteos): `6613e5df2d1659b1aabbb19c` [igual] — PP mãos na cintura; nosso braços cruzados
- **Agachamento com bola entre os joelhos** (Quadril e glúteos): `6613e7cc2d1659b1aabbb239` [próximo] — PP agacha até 90°; nosso agachamento parcial

### `kineti-supine-arm-circles-up` (2 exercícios · `lib: kineti` · props: `nenhum`)

- **Círculos de braço com peso em decúbito dorsal** (Ombros e escápulas): `65a9272053a15212d048e865` [igual] — sem halter; frames PP só mostram início
- **Alfabeto no ar em supino** (Ombros e escápulas): `65a9272053a15212d048e6da` [próximo] — PP desenha letras com halter; nosso círculos sem carga

### `kineti-supine-scapular-protraction` (2 exercícios · `lib: kineti` · props: `nenhum`)

- **Protração de escápula em decúbito dorsal** (Ombros e escápulas): `65a9272153a15212d048e92a` [próximo] — nosso bilateral; protração pouco visível
- **Protração escapular em decúbito dorsal** (Ombros e escápulas): `65a9272053a15212d048e8f3` [próximo] — nosso bilateral; protração pouco visível; `65a9272053a15212d048e91b` [próximo] — PP pernas estendidas e unilateral; nosso joelhos dobrados, bilateral

### `kineti-wall-push-up` (2 exercícios · `lib: kineti` · props: `wall`)

- **Flexão de braços na parede** (Ombros e escápulas): `673c9258e10df73c8302d795` [próximo] — nosso quase colado à parede, pouca inclinação e amplitude
- **Flexão de braço na parede com bola suíça** (Ombros e escápulas): `660a61776a80d359d40dce9d` [próximo] — sem bola suíça; pouca inclinação

### `kineti-wall-squat` (2 exercícios · `lib: kineti` · props: `wallback`)

- **Agachamento na parede** (Joelhos): `660a6145b08ac7518f1f811d` [igual] — quadros do PP não mostram a descida; PP com braços ao lado; `664744bf5c2c1f75d4d71e3e` [igual] — quadros do PP não mostram a descida; PP com braços ao lado
- **Agachamento isométrico na parede** (Joelhos): `677b83a899b99fa702b6f487` [próximo] — PP sustenta isometria a 90°; nosso sobe e desce

### `pelvic-tilt-lying` (2 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Báscula de pelve em decúbito dorsal** (Tronco e coluna): `65a9272053a15212d048e85f` [igual] — PP na maca, braços cruzados no peito
- **Báscula pélvica com toalha entre os joelhos** (Tronco e coluna): `65a9272053a15212d048e6fa` [próximo] — PP com toalha entre os joelhos, eleva levemente o quadril

### `trap-stretch` (2 exercícios · `lib: deskbreak` · props: `nenhum`)

- **Alongamento de trapézio superior em pé** (Tronco e coluna): `660a6145b08ac7518f1f80de` [próximo] — PP segura a borda da mesa para fixar o ombro
- **Alongamento de trapézio superior** (Tronco e coluna): `660a6145b08ac7518f1f8106` [próximo] — PP segura a borda da mesa para fixar o ombro; `65a9272053a15212d048e64b` [próximo] — PP usa a mão do lado inclinado para puxar a cabeça

---

## 2. Close-ups de mão (`lib: "hand"` — sem avatar 3D/Lottie)

Estes 8 vídeos usam cenas dedicadas em `render_hand.py` / `export_hand.py` e agrupam 75 exercícios de punho, antebraço e dedos com variações fortes de direção, carga e posição.

### `kineti-wrist-flexion-extension` (25 exercícios · cena `wrist_flexion_extension`)

- **Extensão de punho sentado** (`664744bf5c2c1f75d4d71e44`, `65b09dc54ad825d03040720f`)
- **Flexão de punho na mesa** (`664744bf5c2c1f75d4d71e97`)
- **Flexão de punho sentado** (`65a9272153a15212d048ea49`)
- **Flexão de punho com halter** (`65a9272153a15212d048eb53`)
- **Flexão e extensão de punho sentado** (`65b09dc54ad825d030407222`)
- **Extensão de punho com halter apoiado na mesa** (`660a6145b08ac7518f1f818d`)
- **Extensão de punho com peso sentado** (`65a9272153a15212d048eb0f`)
- **Flexão de punho com peso (palma para cima)** (`660a6145b08ac7518f1f8196`, `664744bf5c2c1f75d4d71e4c`)
- **Extensão de punho com peso (palma para baixo)** (`664744bf5c2c1f75d4d71e4b`)
- **Flexão passiva de punho com palma para baixo** (`664744bf5c2c1f75d4d71e49`)
- **Extensão de punho com faixa elástica (palma para baixo)** (`660a6145b08ac7518f1f818b`)
- **Extensão de punho com faixa elástica** (`65b09dc54ad825d0304073db`)
- **Flexão de punho com elástico sentado** (`660a6145b08ac7518f1f8193`)
- **Extensão de punho assistida** (`660a6145b08ac7518f1f8126`)
- **Flexão de punho assistida com palma para cima** (`660a6145b08ac7518f1f8191`)
- **Flexão de punho com faixa elástica (palma para cima)** (`664744bf5c2c1f75d4d71e4a`, `660a6145b08ac7518f1f8194`)
- **Alongamento de flexores de punho com apoio na mesa** (`660a6145b08ac7518f1f819b`)
- **Mobilização de extensão de punho** (`660a6145b08ac7518f1f8127`)
- **Isometria de flexão de punho sentado** (`65b09dc54ad825d0304072e2`)
- **Extensão de punho isométrica com resistência** (`660a6145b08ac7518f1f818a`)
- **Extensão passiva de punho na mesa** (`660a6145b08ac7518f1f7f4b`)
- **Extensão de punho em decúbito dorsal** (`65b09dc54ad825d0304073d9`)
- **Isometria de flexão de punho em prono** (`660a6145b08ac7518f1f7f0d`, `664744bf5c2c1f75d4d71e48`)
- **Isometria de extensão de punho em decúbito ventral** (`664744bf5c2c1f75d4d71e45`)
- **Extensão isométrica de punho em prono** (`660a6145b08ac7518f1f7f0c`)

### `kineti-wrist-deviation` (17 exercícios · cena `wrist_deviation`)

- **Desvio radial e ulnar do punho (palma para baixo)** (`660a6145b08ac7518f1f819f`)
- **Desvio radial e ulnar sentado** (`65a9272153a15212d048eadd`)
- **Desvio radial e ulnar do punho sentado** (`65b09dc54ad825d030407221`)
- **Desvio radial ativo sentado com apoio** (`660a6145b08ac7518f1f7f6c`)
- **Desvio radial do punho com faixa elástica** (`660a6145b08ac7518f1f81a0`)
- **Fortalecimento de desvio radial do punho com halter** (`660a6145b08ac7518f1f81a1`)
- **Fortalecimento de desvio radial do punho com peso** (`664744bf5c2c1f75d4d71e43`)
- **Desvio radial do punho com halter** (`65b09dc54ad825d03040730d`)
- **Desvio ulnar resistido com faixa elástica** (`660a6145b08ac7518f1f8101`, `660a6145b08ac7518f1f81a3`)
- **Desvio lateral passivo do punho com palma na mesa** (`660a6145b08ac7518f1f81a2`)
- **Desvio radial isométrico** (`664744bf5c2c1f75d4d71d90`)
- **Desvio ulnar isométrico** (`664744bf5c2c1f75d4d71d91`)
- **Isometria de desvio radial do punho** (`660a6145b08ac7518f1f7f05`)
- **Desvio radial do punho com halter em pé** (`660a6145b08ac7518f1f7f6d`)
- **Desvio ulnar com halter** (`660a6145b08ac7518f1f8102`)
- **Desvio radial do punho com carga** (`664744bf5c2c1f75d4d71e42`)
- **Desvio radial de punho com halter** (`65a9272153a15212d048ea56`)

### `kineti-forearm-pronation-supination` (11 exercícios · cena `forearm_pronation_supination`)

- **Pronação de antebraço com elástico** (`660a6145b08ac7518f1f7f66`)
- **Pronação e supinação de antebraço com halter** (`664744bf5c2c1f75d4d71e30`)
- **Pronossupinação de antebraço com halter** (`660a6145b08ac7518f1f80da`)
- **Fortalecimento de supinação do antebraço com elástico** (`660a6145b08ac7518f1f80dc`)
- **Fortalecimento de supinação do antebraço com faixa elástica** (`660a6144b08ac7518f1f7e72`)
- **Pronação do antebraço com elástico (braços cruzados)** (`660a6144b08ac7518f1f7e6f`)
- **Supinação de antebraço com massa terapêutica (pegada de chave)** (`660a6144b08ac7518f1f7e73`)
- **Alongamento de supinadores em pé** (`65a9272153a15212d048eb15`)
- **Pronação e supinação de antebraço assistida em prono** (`664744bf5c2c1f75d4d71e32`)
- **Pronação de antebraço assistida com bastão em prono** (`664744bf5c2c1f75d4d71da4`)
- **Pronação assistida de antebraço em prono** (`660a6144b08ac7518f1f7d8d`)

### `kineti-grip-ball-squeeze` (5 exercícios · cena `grip_ball_squeeze`)

- **Aperto de bola macia** (`664744bf5c2c1f75d4d71e1c`)
- **Preensão palmar com bola** (`660a6145b08ac7518f1f7f63`)
- **Apertar bola pequena sentado** (`65b09dc54ad825d03040723e`)
- **Fortalecimento de preensão palmar com bola** (`660a6145b08ac7518f1f81a5`)
- **Flexão de dedos com bola de espuma** (`664744bf5c2c1f75d4d71e1d`)

### `kineti-open-close-hand` (5 exercícios · cena `open_close_hand`)

- **Abrir e fechar a mão com braço apoiado** (`65a9272053a15212d048e84e`)
- **Abrir e fechar a mão com cotovelo apoiado** (`65b09dc54ad825d0304072f8`)
- **Flexão e extensão de dedos (palma para cima)** (`660a6144b08ac7518f1f7e63`, `664744bf5c2c1f75d4d71d8e`)
- **Bombeamento de mãos sentado** (`660a61776a80d359d40dce42`)
- **Abrir e fechar as mãos** (`65a9272053a15212d048e728`)

### `kineti-mcp-flexion` (4 exercícios · cena `mcp_flexion`)

- **Flexão das articulações metacarpofalângicas (mão em L)** (`660a6144b08ac7518f1f7e68`)
- **Flexão das articulações metacarpofalângicas (posição intrínseco plus)** (`664744bf5c2c1f75d4d71d84`)
- **Flexão e extensão das articulações metacarpofalângicas com a palma na mesa** (`660a6144b08ac7518f1f7e69`)
- **Flexão e extensão das articulações da base dos dedos** (`664744bf5c2c1f75d4d71d85`)

### `kineti-thumb-abduction` (4 exercícios · cena `thumb_abduction`)

- **Abdução e adução do polegar na mesa** (`660a6145b08ac7518f1f80f2`)
- **Abdução radial e extensão do polegar (palma para cima)** (`660a6145b08ac7518f1f80f0`)
- **Fortalecimento isométrico para abdução do polegar** (`660a6145b08ac7518f1f7f07`)
- **Abdução e extensão do polegar com massa terapêutica** (`660a6145b08ac7518f1f80f1`)

### `kineti-thumb-flexion` (4 exercícios · cena `thumb_flexion`)

- **Flexão do polegar com palma para cima** (`664744bf5c2c1f75d4d71e35`)
- **Mobilização passiva de adução do polegar** (`660a6145b08ac7518f1f80f3`)
- **Flexão da ponta do polegar** (`660a6145b08ac7518f1f80eb`)
- **Fortalecimento de flexão do polegar com resistência** (`664744bf5c2c1f75d4d71e36`)

---

## 3. Prioridade Média · Divergência leve / variação próxima

Compartilhamentos onde o movimento principal é o mesmo, mas há diferença secundária (ritmo, posição das mãos, olho fechado, amplitude menor ou acessório opcional).

| `videoId` | Qtd | Exercícios / Divergências principais |
|---|---:|---|
| `kineti-wall-calf-stretch` | 6 | Alongamento dinâmico de panturrilha na parede (PP dinâmico: pés paralelos, alterna descida dos calcanhares, PP dinâmico: pés paralelos, alterna descida dos calcanhares); Alongamento de panturrilha na parede (joelho esticado) (igual); Alongamento de panturrilha na parede (igual); Alongamento de panturrilha na parede (joelho estendido) (igual); Alongamento de panturrilha na parede (gastrocnêmio) (igual); Alongamento de panturrilha com apoio na parede (PP dobra o joelho da frente e retorna, ritmado) |
| `kineti-push-up` | 5 | Flexão de braços (igual); Flexão de braços com mãos desalinhadas (PP com uma mão mais à frente); Flexão de braços com deslocamento lateral (PP desloca o tronco para os lados embaixo); Flexão de braços com salto (aberto e fechado) (PP salta abrindo e fechando mãos e pés); Prancha dinâmica (subida e descida) (prancha alta para antebraços, um braço de cada vez; sem flexão) |
| `kineti-single-leg-stance-supported` | 5 | Equilíbrio unipodal com olhos abertos e apoio próximo (PP sem mão no apoio, braços abertos para equilíbrio); Equilíbrio unipodal com apoio de cadeira (PP de frente, pé sobe pouco); Equilíbrio unipodal ao lado da cadeira (PP sem segurar a cadeira); Equilíbrio unipodal com apoio (PP apoia na maca, joelho dobrado para trás); Equilíbrio unipodal com olhos fechados (PP de olhos fechados, PP de olhos fechados) |
| `kineti-step-heel-drop-single` | 5 | Flexão plantar excêntrica unilateral no degrau (PP sobe com os dois pés e desce com um); Flexão plantar unilateral no degrau com apoio (PP apoia numa cadeira); Fortalecimento excêntrico de panturrilha no degrau (unilateral) (PP sobe com os dois pés e desce com um; apoio em cadeira); Panturrilha unilateral no degrau com apoio (PP apoia numa cadeira); Elevação de calcanhar excêntrica com queda rápida (PP desce rápido com parada brusca, sem apoio) |
| `heel-slides` | 4 | Deslizamento de calcanhar em supino (PP começa com a perna esticada e a outra dobrada, PP na maca, começa com pernas esticadas); Deslizamento de calcanhar (flexão de quadril e joelho) (PP na maca, apoiada nos cotovelos, começa com pernas esticadas); Flexão de pernas alternada em decúbito dorsal (PP dobra uma perna e depois a outra, mantendo ambas dobradas); Deslizamento de calcanhar com ativação abdominal (PP na maca) |
| `jab-cross-step` | 4 | Passo à frente com soco alternado (PP passo largo à frente com flexão dos joelhos (avanço)); Passo com soco cruzado (PP passo à frente mais amplo); Passo à frente com soco cruzado (PP passo mais amplo, gira mais o tronco); Passo com soco alternado (PP passo à frente mais amplo) |
| `kineti-foam-stand-feet-together-supported` | 4 | Equilíbrio em pé com pés juntos e rotação de cabeça sobre colchonete (mão fica apoiada na cadeira; disco em vez de colchonete); Equilíbrio bípede sobre almofada de espuma (PP estático sem apoio; nós com rotação e mão na cadeira); Equilíbrio em pé sobre espuma com pés juntos, olhos fechados e rotação cervical (olhos fechados não visíveis; mão fica apoiada); Treino de equilíbrio em espuma com rotação cervical e olhar fixo (mão apoiada na cadeira; PP sem apoio, olhar fixo) |
| `kineti-plank-protraction` | 4 | Protração escapular em posição de prancha (PP em quatro apoios com joelhos flexionados suspensos; nosso prancha alta); Protração escapular em prancha alta (PP parte de quatro apoios antes da prancha); Prancha com protração escapular (igual); Prancha com subida no degrau e protração escapular (PP de joelhos com mãos subindo no degrau; nosso prancha alta no chão) |
| `kineti-single-leg-hop-line` | 4 | Salto unipodal frente e trás sobre linha (igual, igual); Salto unipodal para frente e para trás sobre linha (igual); Salto Unipodal para Frente (PP saltos só para frente ao longo da linha, mãos na cintura); Salto unipodal multidirecional (PP multidirecional: frente, trás e lados) |
| `kineti-stand-feet-together-supported` | 4 | Rotação cervical em pé para equilíbrio (mão apoiada na cadeira; PP sem apoio); Equilíbrio em pé com pés juntos e rotação de cabeça (olhos fechados) (olhos fechados não visíveis; mão fica apoiada); Equilíbrio em pé com pés juntos e rotação cervical (mão fica apoiada; rotação cervical pequena); Equilíbrio em pé com pés juntos e olhos fechados (PP estático de olhos fechados, sem rotação; mão apoiada) |
| `kineti-step-up` | 4 | Subida no degrau (vídeo PP é placeholder; PP com mãos na cintura, vídeo PP é placeholder; pé da frente fica no degrau); Subida no degrau (Step-up) (PP com apoio lateral numa cadeira e alterna a perna, PP com mãos na cintura); Subida e descida no degrau (vídeo PP indisponível (403)); Subida no degrau com equilíbrio (PP sustenta a outra perna no ar alguns segundos) |
| `kineti-supine-chin-tuck` | 4 | Retração cervical em decúbito dorsal (PP pernas estendidas na maca); Recolhimento de queixo (Chin Tuck) deitado (sem toalha sob o pescoço); Fortalecimento de flexores profundos do pescoço em supino (PP eleva a cabeça após a retração; nosso só retração); Flexão cervical profunda com retração (PP eleva a cabeça após a retração; nosso só retração) |
| `kineti-table-weight-bearing` | 4 | Descarga de peso em membros superiores em pé (PP apoia na maca); Estabilização escapular com descarga de peso (PP também desloca o peso para os lados; foco escapular); Estabilização escapular com descarga de peso posterior (PP de costas para a maca, mãos atrás com dedos para trás); Estabilização escapular com transferência de peso posterior (PP de costas para a maca, transfere peso para um braço) |
| `prone-w-squeeze` | 4 | Retração escapular em prono (PP com testa na toalha, braços mais abertos); Retração escapular em prono com braços em L (PP com testa na toalha); Retração escapular em prono com braços a 90 graus (igual); Extensão de tronco com retração escapular em prono (PP também eleva levemente o peito) |
| `toe-taps` | 4 | Toque de calcanhar alternado em supino (igual); Estabilização abdominal com toque de calcanhar (quadros do PP não mostram as pernas elevadas; texto descreve o mesmo); Ativação de transverso com extensão de pernas em supino (PP estende a perna à frente sem tocar o chão); Elevação de perna única (Pilates) (PP parte com pés no chão e eleva uma perna só) |
| `bird-dog` | 3 | Perdigueiro (igual); Perdigueiro dinâmico (PP leva cotovelo ao joelho sob o corpo entre as extensões); Perdigueiro com flexão de tronco (PP junta cotovelo e joelho arredondando as costas) |
| `chair-cross-body-stretch` | 3 | Alongamento de ombro cruzando o braço sentado (igual); Alongamento de adução horizontal de ombro com toalha (sem toalha na axila; PP cruza braço baixo, na altura da cintura); Alongamento da cápsula superior do ombro com toalha (sem toalha na axila; PP cruza braço baixo, na altura da cintura) |
| `dead-bug` | 3 | Dead Bug (Inseto Morto) (PP na maca); Dead Bug (Coordenação Braços e Pernas) (igual); Dead bug (estabilização abdominal) (PP com uma perna estendida no chão; braço e perna abrem lateralmente) |
| `figure-four-stretch` | 3 | Alongamento de piriforme deitado (Figura 4) (PP mantém o pé de apoio no chão, sem puxar a coxa ao peito); Alongamento de piriforme deitado (PP puxa um joelho ao ombro oposto, outra perna esticada); Alongamento da banda iliotibial em decúbito dorsal (PP empurra o joelho de baixo para o lado (banda iliotibial), sem puxar ao peito) |
| `gentle-curl-up` | 3 | Abdominal supra (PP com mãos atrás da cabeça, PP com mãos atrás da cabeça); Abdominal supra com joelhos flexionados (igual); Abdominal McGill Curl-up (McGill: uma perna esticada, mãos sob a lombar, amplitude mínima) |
| `kineti-backward-lunge` | 3 | Afundo reverso com mãos na cintura (mãos na cintura nos dois); Afundo reverso (PP com braços soltos; nosso com mãos na cintura); Afundo reverso alternado (PP com braços soltos; nosso com mãos na cintura) |
| `kineti-ball-seated-march` | 3 | Marcha sentada na bola suíça (quadros do PP não mostram a elevação; PP com mãos na cintura); Flexão de quadril sentado na bola (quadros do PP não mostram a elevação; PP com mãos na cintura); Ativação de core com flexão de quadril na bola (PP com braços abertos em cruz e pés juntos; nosso mãos na bola) |
| `kineti-chair-neck-flexion-stretch` | 3 | Alongamento suboccipital sentado com auxílio (duas mãos atrás da cabeça; retração prévia não evidente); Flexão cervical assistida sentada (duas mãos atrás da cabeça (PP uma)); Alongamento de flexão cervical e torácica alta sentado (PP sem mãos, curva também a torácica alta) |
| `kineti-crunch-hands-behind-head` | 3 | Abdominal completo (PP faz abdominal completo, sobe até sentar); Abdominal supra com pernas estendidas e mãos na nuca (PP com pernas estendidas no chão); Abdominal com pressão nos calcanhares (PP pressiona calcanhares no chão no topo) |
| `kineti-feet-together-stance` | 3 | Equilíbrio estático com pés juntos (PP com maca próxima); Equilíbrio em pé com pés juntos (PP com cadeira ao lado, mão solta no início, PP com cadeira ao lado, PP com mão na cadeira); Equilíbrio em pé com pés juntos e olhos fechados (PP de olhos fechados, cadeira ao lado, PP de olhos fechados) |
| `kineti-foam-tandem-supported` | 3 | Equilíbrio em base tandem sobre espuma com rotação de cabeça (sem rotação da cabeça visível; mão apoiada); Equilíbrio em base tandem sobre espuma com olhos fechados (mão apoiada na cadeira; PP sem apoio, olhos fechados); Equilíbrio em base tandem sobre almofada (mão fica apoiada na cadeira; disco em vez de almofada) |
| `kineti-four-square-hops` | 3 | Saltos em quadrado com os dois pés (igual); Salto em quatro quadrados (sentido horário) (igual); Salto em oito no grid de 4 quadrados (PP padrão em oito com saltos diagonais) |
| `kineti-lateral-lunge` | 3 | Afundo lateral (mãos nos joelhos; PP mãos unidas no peito, mãos nos joelhos; PP mãos unidas no peito); Agachamento lateral alternado (mãos nos joelhos; PP mãos unidas no peito, mãos nos joelhos; PP mãos unidas no peito); Passos à frente e laterais para equilíbrio (Kineti faz afundo lateral; PP dá passos curtos à frente e ao lado) |
| `kineti-single-leg-bridge` | 3 | Ponte unilateral com perna estendida (PP começa com a perna esticada no chão); Ponte unilateral (PP deixa o pé de cima só um pouco suspenso, com o joelho dobrado); Ponte unilateral com elevação de perna estendida (com o quadril elevado, sobe e desce a perna esticada) |
| `kineti-standing-shoulder-extension` | 3 | Extensão de ombro em pé (igual); Extensão de ombro ativa em pé (Kineti um braço; PP os dois braços juntos); Extensão de ombro com peso no punho (sem caneleira de peso no punho) |
| `kineti-step-fast-feet` | 3 | Troca lateral rápida de pés no step (PP de lado para o step, troca lateral; nosso de frente); Troca de pés no step com salto (PP mãos na cintura); Salto tesoura no step (PP mãos na cintura) |
| `knees-to-chest-hug` | 3 | Abraço de joelhos bilateral em supino (PP começa com pernas esticadas, traz um joelho de cada vez); Abraço de joelhos no peito (bilateral) (PP na maca com travesseiro); Mobilização de quadril em círculos (supino) (PP faz círculos com os joelhos junto ao peito) |
| `lunge-hip-flexor-stretch` | 3 | Alongamento de flexores de quadril em base alternada (PP com passo bem mais largo e quadril mais projetado); Alongamento de flexores de quadril em pé (igual); Alongamento de flexores de quadril em pé com apoio (PP apoia as mãos no encosto de uma cadeira, passo mais largo) |
| `lying-hamstring-stretch` | 3 | Alongamento de posterior de coxa em supino (PP eleva a perna sem segurar com as mãos); Alongamento de isquiotibiais com faixa em decúbito dorsal (PP usa faixa no pé, perna de baixo esticada no início); Alongamento dinâmico de isquiotibiais em supino (PP segura a coxa a 90° e estende/flexiona o joelho ritmicamente) |
| `plank-full` | 3 | Prancha alta (PP já começa na prancha); Prancha abdominal sobre os antebraços (PP apoiada nos antebraços); Prancha ventral sobre antebraços (PP apoiada nos antebraços) |
| `prone-heel-to-seat` | 3 | Flexão de joelho em decúbito prono (PP com testa apoiada na toalha); Flexão de joelho em prono (fase excêntrica) (PP para o pé antes de encostar no chão); Fortalecimento excêntrico de isquiotibiais em prono (assistido) (PP usa a perna boa para ajudar a dobrar; desce só a exercitada) |
| `prone-superman` | 3 | Extensão lombar em prono (Super-homem) (PP eleva mais peito e pernas); Extensão de tronco em prono com braços ao lado do corpo (PP com braços ao lado do corpo, só peito sobe, pernas no chão); Extensão de tronco em prono com queixo no peito (PP testa sobre as mãos, só cabeça e peito sobem, queixo recolhido) |
| `standing-trunk-twist` | 3 | Rotação de tronco em pé (PP com braços relaxados ao lado do corpo); Rotação de tronco e pescoço em pé (PP com braços ao lado; enfatiza rotação do pescoço); Rotação de tronco em pé com carga (PP com carga, leva a mão ao ombro oposto) |
| `arm-pendulum` | 2 | Exercício pendular de ombro (adução e abdução) (tronco ereto, sem inclinar nem apoiar a mão; dois braços); Pêndulo de Codman com peso (flexão e extensão) (tronco ereto, sem apoio nem halter; balanço lateral, não frente-trás) |
| `bird-dog-easy` | 2 | Elevação de braço em quatro apoios (igual); Extensão de perna em quatro apoios com pé no chão (PP estende a perna para trás com pé no chão; nosso eleva o braço) |
| `chair-heel-raises` | 2 | Elevação de calcanhares sentado (igual); Panturrilha sentada com carga (sem peso sobre os joelhos) |
| `chair-knee-extension` | 2 | Extensão de joelho sentada (45 graus) (PP na maca, pernas penduradas); Flexão de joelho sentado com faixa elástica (PP flexão de joelho contra elástico (isquiotibiais), não extensão) |
| `chair-wrist-circles` | 2 | Circundução de punhos sentado (PP antebraços sobre as coxas); Circundução de punho sentado com apoio (PP outra mão segura o cotovelo como apoio) |
| `chest-opener-clasp` | 2 | Alongamento de peitoral e ombros com mãos entrelaçadas atrás das costas (PP eleva os braços esticados para trás e para cima); Alongamento de peitoral menor em pé (igual) |
| `donkey-kick` | 2 | Extensão de quadril em quatro apoios (Coice) (igual); Extensão de quadril em quatro apoios (PP estende a perna reta para trás; nosso com joelho dobrado) |
| `gentle-cobra` | 2 | Extensão de tronco em prono (igual); Extensão de tronco em prono (Cobra) (PP estica os braços e olha para o teto; nosso com cotovelos dobrados) |
| `kineti-ball-pelvic-tilt` | 2 | Mobilização pélvica na bola suíça (PP isola a pelve com mãos na cintura; nosso curva o tronco todo); Mobilização pélvica anteroposterior na bola suíça (PP isola a pelve com mãos na cintura; nosso curva o tronco todo) |
| `kineti-ball-reverse-sit-up` | 2 | Abdominal reverso sentado na bola (igual); Abdominal com rotação na bola suíça (sem rotação do tronco antes de inclinar) |
| `kineti-ball-seated-band-row` | 2 | Remada sentada na bola suíça com faixa elástica (igual); Remada unilateral sentada na bola com elástico (PP rema com um braço só) |
| `kineti-ball-seated-shoulder-abduction` | 2 | Abdução e adução de ombros na bola suíça (PP eleva até as mãos se tocarem acima da cabeça; nosso para nos ombros); Estabilização de tronco na bola suíça com elevação de braços (PP eleva em arco até acima da cabeça; nosso para nos ombros) |
| `kineti-ball-seated-shoulder-flexion` | 2 | Flexão de ombro sentado na bola suíça (PP eleva um braço só, outra mão na cintura; quadros sem movimento); Elevação frontal de braços na bola suíça (quadros do PP não mostram a elevação) |
| `kineti-ball-seated-trunk-rotation` | 2 | Rotação de tronco sentado na bola suíça com braços cruzados (quadros do PP não mostram a rotação; texto igual); Rotação de tronco sentado na bola suíça com braços estendidos (PP segura bola com braços estendidos à frente) |
| `kineti-band-ankles-knee-raise` | 2 | Flexão de quadril em pé com faixa elástica (vídeo PP com elástico ancorado atrás, não nos tornozelos); Flexão de quadril em pé com elástico (PP eleva perna com joelho estendido) |
| `kineti-band-pnf-d1` | 2 | Fortalecimento de ombro com elástico (Diagonal PNF D1) (igual); Equilíbrio em base tandem com movimento diagonal de braço e elástico (sem base tandem; PP outra mão segura o elástico) |
| `kineti-calf-stretch-toes-up` | 2 | Alongamento de panturrilha unilateral com antepé elevado (PP mãos na cintura); Alongamento de panturrilha com toalha sob os dedos (PP apoia mãos na mesa, toalha sob dedos, outra perna erguida) |
| `kineti-chair-ball-roll-side` | 2 | Estabilização escapular com bola suíça sentado (bola no chão, não elevada; braço baixo); Deslocamento lateral de tronco sentado com apoio em bola suíça (PP inclina tronco sobre bola na maca; nós rolamos com o braço) |
| `kineti-chair-band-ankle-eversion` | 2 | Eversão de tornozelo com elástico sentado (amplitude de eversão pequena; PP faixa ancorada ao lado); Eversão excêntrica de tornozelo com elástico sentado (PP excêntrico: outro pé estica o elástico e retorno é resistido) |
| `kineti-chair-chin-tuck-forearms-table` | 2 | Retração e flexão cervical sentado à mesa (igual); Retração cervical sentado com apoio na mesa (nosso flexiona a cabeça; PP só retrai olhando à frente) |
| `kineti-chair-neck-side-stretch` | 2 | Alongamento de escalenos sentado (falta levar o queixo para cima e para trás); Alongamento do Esternocleidomastoideo Sentado (mão atrás das costas, não na clavícula; sem rotação/extensão) |
| `kineti-chair-side-bend-arm-on-table` | 2 | Alongamento lateral do tronco e ombro sobre a mesa sentado (igual); Alongamento lateral do tronco com bola suíça na mesa (PP em pé com braço sobre bola suíça na mesa) |
| `kineti-close-push-up` | 2 | Flexão de braços com mãos próximas (mãos menos próximas que no PP); Flexão de braços diamante (sem posição diamante das mãos) |
| `kineti-crunch-oblique-ball` | 2 | Abdominal oblíquo com bola (igual); Abdominal com bola suíça e alcance alternado (PP segura bola suíça grande sobre o abdômen) |
| `kineti-curl-up-arms-crossed` | 2 | Abdominal curto com braços cruzados (PP com pernas esticadas no chão); Abdominal supra com braços cruzados (PP começa com pernas esticadas e dobra antes) |
| `kineti-figure4-bridge` | 2 | Ponte glútea unilateral com perna cruzada no step (nosso perna livre estendida, não cruzada; PP pé no step); Ponte unilateral com perna cruzada (nosso perna livre estendida, não cruzada sobre o joelho) |
| `kineti-knee-push-up` | 2 | Flexão de braços com apoio dos joelhos (comparado pelo texto (vídeo é placeholder), comparado pelo texto (vídeo é placeholder)); Flexão de braços diamante com joelhos apoiados (mãos juntas em diamante sob o peito; as nossas ficam afastadas) |
| `kineti-knee-up-crunch` | 2 | Abdominal supra com pernas elevadas (PP mãos na nuca; nosso braços estendidos ao teto); Abdominal com pernas elevadas (PP mãos na nuca; nosso braços estendidos ao teto) |
| `kineti-leg-spreaders` | 2 | Abertura de pernas em V (supino) (nosso pernas mais baixas que no PP); Abdominal tesoura horizontal em supino (PP fecha cruzando as pernas; nosso só abre e fecha) |
| `kineti-long-sit-band-dorsiflexion` | 2 | Dorsiflexão de tornozelo com faixa elástica (PP faixa presa na mão; nosso ancorada em poste); Fortalecimento de dorsiflexão do tornozelo com faixa elástica sentado (PP calcanhar sobre a canela oposta, faixa presa no outro pé) |
| `kineti-long-sit-band-inversion` | 2 | Inversão de tornozelo com elástico (pernas cruzadas) (PP perna cruzada sobre a outra; nosso pernas lado a lado, inversão quase invisível); Fortalecimento de eversão do tornozelo com elástico (PP faz eversão (direção oposta); nosso é inversão) |
| `kineti-lumbar-rotation-balls` | 2 | Rotação de tronco e pelve em supino com bola (PP leva braços para o lado oposto; nosso braços fixos para o teto); Rotação lombar com estabilização de braços e bola (quadros do PP pouco claros; texto bate com o nosso) |
| `kineti-pillow-legs-ankle-pumps` | 2 | Elevação de pernas para drenagem linfática (acrescenta bombeamento de tornozelo; PP só posicionamento estático); Elevação de pernas para drenagem (acrescenta bombeamento de tornozelo; PP estático com pilha mais alta) |
| `kineti-radial-nerve-glide-standing` | 2 | Mobilização do nervo radial em pé (punho e polegar pouco visíveis); Mobilização neural do nervo radial em pé (sem abdução lateral com rotação interna/externa do braço) |
| `kineti-reverse-crunch` | 2 | Abdominal reverso (PP mãos na nuca e vídeo mostra elevação do tronco; nosso só pelve); Abdominal infra (enrolamento invertido) (igual) |
| `kineti-seated-front-raise-dumbbell` | 2 | Flexão de ombro sentado com halter (PP unilateral; quadros do PP não mostram o movimento); Flexão de ombro com halter sentado (PP unilateral, dobra o cotovelo na subida e estende no topo) |
| `kineti-seated-knee-extension-ankle-weight` | 2 | Extensão de joelho sentado com caneleira (igual); Extensão de joelho sentada com carga (45 graus) (PP só até ~45°; nosso extensão completa) |
| `kineti-shoulder-shrugs-dumbbell` | 2 | Encolhimento de ombros com halteres (igual, igual); Encolhimento de ombros com halteres e braços afastados (PP mantém os braços afastados do corpo durante o encolhimento) |
| `kineti-sleeper-stretch` | 2 | Alongamento Sleeper (Cápsula Posterior do Ombro) (PP na maca com travesseiro sob a cabeça); Alongamento de rotação externa de ombro deitado de lado (PP alonga rotação externa (oposta ao sleeper, que é rotação interna)) |
| `kineti-squat-arms-crossed` | 2 | Agachamento excêntrico com apoio de cadeira (sem cadeira para apoiar a subida; mãos nas orelhas); Agachamento com braços cruzados e pegada nas orelhas (agachamento um pouco menos profundo) |
| `kineti-stand-feet-apart-supported` | 2 | Equilíbrio em pé com rotação cervical e olhos fechados (olhos fechados não visíveis; mão fica apoiada, olhos fechados não visíveis; mão fica apoiada); Equilíbrio estático com olhos fechados (PP estático de olhos fechados, sem rotação de cabeça) |
| `kineti-standing-band-row` | 2 | Remada curvada com elástico (PP pisa na faixa em vez de ancorar no poste); Remada em pé com faixa elástica (PP tronco ereto, faixa presa à frente na altura do peito, PP tronco ereto, faixa presa à frente na altura do peito) |
| `kineti-step-bridge` | 2 | Ponte com pés no step (igual); Ponte unilateral com pés no step (PP estende uma perna no alto da ponte) |
| `kineti-step-hip-hike` | 2 | Elevação pélvica no degrau (PP com mãos na cintura); Elevação de quadril no degrau (Hip Hike) (PP apoia a mão numa cadeira) |
| `kineti-step-tap-markers-supported` | 2 | Passo coordenado sobre marcadores com olhos fechados (PP passo com olhos fechados); Passo coordenado para alvos com apoio (frames PP só mostram preparo) |
| `kineti-step-to-marks` | 2 | Treino de marcha com aumento do passo (PP passo largo à frente na marca; nosso passo curto no lugar); Treino de marcha com passos curtos e pausa (igual) |
| `kineti-step-up-knee-drive` | 2 | Subida no degrau com transposição de obstáculo (PP passa o pé sobre um obstáculo (banqueta ausente)); Equilíbrio no step com olhos fechados (PP sustenta equilíbrio no degrau de olhos fechados, sem impulso do joelho) |
| `kineti-step-up-same-arm` | 2 | Subida no degrau com elevação de braço (igual); Subida no step com elevação de joelho e desenvolvimento de ombros (PP com halteres, desenvolvimento dos dois braços e elevação de joelho) |
| `kineti-stick-half-kneel-soleus` | 2 | Alongamento de sóleo em semiajoelhado com bastão (igual); Mobilização de tornozelo com elástico em semiajoelhado (PP pé da frente no step e elástico no tornozelo, sem bastão) |
| `kineti-stick-shoulder-flexion` | 2 | Flexão de ombro com bastão (frames PP só mostram pegada do bastão); Flexão de ombro assistida com bastão em pé (PP assistido assimétrico: braço sadio empurra o afetado) |
| `kineti-supine-elbow-flexion` | 2 | Flexão de cotovelo deitado (nosso braço sai do chão (flexão de ombro); cotovelo deveria ficar apoiado); Flexão de cotovelo em supino (PP parte de 90° com antebraço vertical; nosso braço sai do chão) |
| `kineti-supine-shoulder-flexion-90` | 2 | Flexão de ombro a 90° em decúbito dorsal (igual); Flexão de ombro assistida em decúbito dorsal (PP a mão oposta segura o punho e auxilia a elevação) |
| `kineti-tandem-stance-arms-out` | 2 | Equilíbrio em base tandem com rotação de cabeça e braços abertos (sem rotação da cabeça visível); Equilíbrio em posição tandem com olhos fechados (olhos fechados não visíveis) |
| `kineti-wall-ball-single-leg-squat` | 2 | Agachamento unilateral com bola na parede (PP bola na lateral do quadril; nosso bola nas costas); Agachamento na parede com bola e apoio unipodal (PP agacha bipodal e só no fundo tira um pé) |
| `lateral-raise` | 2 | Abdução de ombro em pé (PP unilateral, punho fechado); Abdução de ombro excêntrica com braço elevado (PP parte do braço no alto; foco na descida lenta, unilateral) |
| `neck-nod` | 2 | Flexão e extensão de pescoço (igual); Alongamento cervical em pé (flexão, extensão, inclinação e rotação) (PP sequência inclui inclinação e rotação além de flexão/extensão) |
| `open-book` | 2 | Rotação de tronco em decúbito lateral com braço estendido (PP com toalha sob o joelho de cima); Rotação torácica sentado nos calcanhares (PP ajoelhada sentada nos calcanhares, antebraço no chão) |
| `seated-side-bend` | 2 | Alongamento lateral do tronco sentado (igual); Alongamento do grande dorsal sentado (PP flexão + rotação com cabeça baixa (dorsal); nosso inclinação lateral) |
| `side-step-arm-swing` | 2 | Caminhada lateral com passos largos (PP sem balanço de braços; passos largos deslocando vários metros); Caminhada lateral (PP sem balanço de braços; desloca-se em sequência) |
| `sit-back-squat` | 2 | Agachamento básico (igual); Agachamento livre (PP com mãos unidas no peito e um pouco mais fundo) |
| `standing-hamstring-curl` | 2 | Flexão de joelho em pé com apoio na parede (igual); Flexão de joelho em pé com caneleira (sem caneleira) |
| `standing-side-bend-reach` | 2 | Inclinação lateral do tronco em pé (nosso leva braço sobre a cabeça; PP só desliza mão na coxa); Alongamento lateral do tronco em pé com braço sobre a cabeça (igual) |
| `wide-mini-squat` | 2 | Agachamento sumô (PP é agachamento sumô fundo; o nosso está sendo refeito para igualar (validação 13/11)); Agachamento sumô com halter (PP é agachamento sumô fundo; o nosso está sendo refeito para igualar (validação 13/11)) |

---

## 4. Sinônimos / equivalentes seguros (não precisam desmembrar)

69 vídeos (156 exercícios) têm apenas variações nominais ou contexto de clínica (ex.: colchonete vs maca). Exemplos:

- `kineti-long-sit-ankle-inversion-eversion` (5x): Eversão de tornozelo sentado com pernas estendidas / Inversão de tornozelo sentado com pernas estendidas / Eversão bilateral de tornozelo sentado / Eversão de tornozelo sentado / Eversão ativa do tornozelo sentado
- `floor-ankle-pumps` (4x): Flexão plantar de tornozelo sentado com pernas estendidas / Dorsiflexão de tornozelo sentado com pernas esticadas / Dorsiflexão de tornozelo sentado (pernas esticadas) / Flexão plantar unilateral sentado
- `kineti-sit-to-stand-arms-forward` (4x): Sentar e levantar da cadeira com braços à frente / Sentar e levantar com braços à frente / Sentar e levantar de superfície alta com braços à frente / Sentar e levantar da cadeira com mãos entrelaçadas
- `prone-leg-lift` (4x): Extensão de quadril em prono alternada / Extensão de quadril em decúbito ventral / Extensão de quadril em prono / Extensão de quadril em prono com rotação externa
- `glute-bridge` (3x): Ponte / Ponte pélvica articulada / Ponte de glúteo com rotação externa
- `kineti-backward-walking` (3x): Marcha à ré / Caminhada de costas / Marcha ré com toque de ponta do pé
- `kineti-front-raise-dumbbell` (3x): Elevação frontal de ombros com halteres / Flexão de ombro com halteres (pegada pronada) / Elevação frontal de braços com halteres
- `kineti-jumping-lunge` (3x): Afundo com salto / Afundo com salto e troca de pernas / Afundo com salto alternado
- `kineti-stick-supine-flexion` (3x): Flexão de ombro assistida com bastão (deitado) / Flexão de ombro assistida com bastão em decúbito dorsal / Flexão de ombro com bastão em supino
- `kineti-supine-ankle-circles` (3x): Circundução de tornozelo em decúbito dorsal / Circundução de tornozelos em decúbito dorsal / Circundução bilateral de tornozelos em decúbito dorsal
- `kineti-supine-iso-hamstring-set` (3x): Isometria de flexores do joelho (isquiotibiais) deitado / Isometria de flexores do joelho em decúbito dorsal / Isometria de posterior de coxa em decúbito dorsal
- `kineti-tuck-jump` (3x): Salto com joelhos ao peito / Salto com joelhos no peito (Tuck Jump) / Agachamento com Salto Grupado
- `standing-back-extension` (3x): Extensão de coluna em pé / Extensão lombar em pé / Extensão de coluna lombar em pé
- `balance-weight-shift-side` (2x): Transferência lateral de peso / Transferência de peso lateral em pé
- `chair-chin-tuck` (2x): Retração cervical sentada / Retração cervical e crescimento axial
