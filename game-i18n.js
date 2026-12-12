// 游戏子页面通用国际化模块
const GAME_TRANSLATIONS = {
    'zh-CN': {
        common: {
            backToHub: '返回游戏大厅',
            score: '分数',
            highScore: '最高分',
            newGame: '重新开始',
            restart: '重新开始',
            start: '开始',
            pause: '暂停',
            resume: '继续',
            help: '帮助',
            howToPlay: '如何玩',
            rules: '游戏规则',
            tips: '游戏技巧',
            gameOver: '游戏结束',
            victory: '胜利',
            level: '关卡',
            time: '时间',
            win: '赢了',
            lose: '输了',
            continue: '继续',
            tryAgain: '再试一次',
            nextLevel: '下一关',
            prevLevel: '上一关',
            menu: '菜单',
            settings: '设置',
            soundOn: '声音开',
            soundOff: '声音关',
            language: '语言'
        },
        ui: {
            clickOrSpace: '点击或按空格键',
            arrowKeys: '使用方向键',
            touchControls: '触屏控制',
            avoidObstacles: '避开障碍物',
            collectItems: '收集物品',
            realTimeScore: '实时计分',
            highScoreRecord: '最高分记录',
            newRecord: '破纪录提示',
            localSave: '本地存储',
            features: '游戏特色',
            howToPlayTitle: '游戏说明',
            goal: '游戏目标',
            controls: '操作方式',
            keyboard: '键盘',
            mobile: '移动端',
            rulesTitle: '游戏规则',
            tipsTitle: '游戏技巧'
        },
        specific: {
            '2048': {
                banner: '经典益智游戏',
                title: '2048',
                desc: '合并相同数字，挑战 2048 方块！',
                helpTitle: '📖 游戏说明',
                goal: '合并相同的数字方块，最终达到 2048！',
                controlsKey: '键盘：使用方向键 ⬆️ ⬇️ ⬅️ ➡️',
                controlsMobile: '移动端：点击屏幕下方的方向按钮',
                rules1: '每次移动时，所有方块会向指定方向滑动',
                rules2: '相同数字的方块碰撞时会合并',
                rules3: '合并后的数字等于两者之和',
                rules4: '每次移动后会随机生成一个新方块（2或4）',
                rules5: '无法移动时游戏结束',
                tip1: '尽量把大数字放在角落',
                tip2: '保持方块按顺序排列',
                tip3: '避免棋盘过于分散',
                tip4: '提前规划移动路线'
            },
            'Flappy-Bird': {
                banner: '经典小鸟飞行游戏',
                title: 'Flappy Bird',
                desc: '点击或按空格键控制小鸟飞翔',
                control: '点击屏幕或按空格键控制',
                goal: '避开管道，飞得更远！'
            },
            'Breakout': {
                banner: '经典打砖块游戏',
                title: 'Breakout',
                desc: '打砖块游戏',
                control: '鼠标或键盘控制'
            },
            'Snake': {
                banner: '经典贪吃蛇游戏',
                title: '贪吃蛇',
                subtitle: '吃食物，变长，活下去！',
                difficulty: '难度选择',
                statistics: '统计数据',
                score: '分数',
                length: '长度',
                best: '最佳',
                resetStats: '重置统计',
                resetStatsTitle: '重置所有统计数据',
                playAgain: '再玩一局',
                difficulty: {
                    easy: '简单',
                    easySpeed: '慢速',
                    medium: '中等',
                    mediumSpeed: '正常',
                    hard: '困难',
                    hardSpeed: '快速'
                },
                stats: {
                    gamesPlayed: '游戏次数',
                    highestScore: '最高分',
                    totalFoodEaten: '总吃食数'
                },
                overlay: {
                    start: '点击或按空格开始游戏',
                    hint: '蛇将自动开始移动 | 使用方向键控制'
                },
                gameOver: {
                    title: '游戏结束！',
                    score: '得分',
                    length: '长度',
                    message: '下次好运！'
                }
            },
            'Tetris': {
                banner: '经典俄罗斯方块',
                title: '俄罗斯方块',
                desc: '经典方块消除游戏',
                rulesBtn: '规则',
                clickToStart: '点击开始游戏',
                nextPiece: '下一个',
                gameOver: '游戏结束',
                control: {
                    move: '移动',
                    rotate: '旋转',
                    drop: '下落'
                },
                stats: {
                    level: '等级',
                    lines: '行数',
                    score: '分数',
                    time: '时间'
                },
                btn: {
                    start: '开始游戏',
                    pause: '暂停',
                    restart: '重新开始',
                    playAgain: '再玩一次'
                },
                tip: {
                    esc: '暂停/继续',
                    space: '硬降'
                },
                rules: {
                    title: '游戏规则',
                    controlsTitle: '操作方式',
                    moveLeftRight: '左右移动方块',
                    rotate: '旋转方块',
                    softDrop: '软降（加速下落）',
                    hardDrop: '硬降（直接落地）',
                    pauseResume: '暂停/继续游戏',
                    objectiveTitle: '游戏目标',
                    obj1: '填满一整行即可消除',
                    obj2: '同时消除多行可获得额外加分',
                    obj3: '等级提升后速度会加快',
                    obj4: '方块堆到顶部时游戏结束',
                    scoringTitle: '计分规则',
                    score1: '消除 1 行：100 分',
                    score2: '消除 2 行：300 分',
                    score3: '消除 3 行：500 分',
                    score4: '消除 4 行：800 分（Tetris！）'
                },
                final: {
                    score: '最终得分',
                    lines: '消除行数',
                    time: '游戏时长',
                    level: '最高等级'
                }
            },
            'Pac-Man': {
                banner: '经典吃豆人游戏',
                title: '🟡 PAC-MAN',
                subtitle: '经典街机游戏 - 收集豆子，躲避幽灵，挑战极限！',
                startTitle: 'PAC-MAN',
                startSubtitle: '准备好开始经典街机冒险了吗？',
                startHint: '收集所有豆子，躲避幽灵！',
                startGame: '开始游戏',
                paused: '已暂停',
                pausedSubtitle: '游戏已暂停',
                resumeGame: '继续游戏',
                backToMenu: '返回主菜单',
                pauseTip: '按 <kbd>P</kbd> 键快速继续',
                pause: '暂停',
                sound: '音效',
                gameRules: '游戏规则',
                controlsTitle: '操作控制',
                controlsDesc: '使用方向键 <kbd>↑</kbd> <kbd>↓</kbd> <kbd>←</kbd> <kbd>→</kbd> 或 <kbd>WASD</kbd> 移动吃豆人',
                collectDotsTitle: '收集豆子',
                collectDotsDesc: '吃掉所有小豆子得分，收集完毕进入下一关卡',
                powerPelletTitle: '能量豆子',
                powerPelletDesc: '吃大豆子可短暂反击幽灵，获得额外高分奖励',
                avoidGhostsTitle: '躲避幽灵',
                avoidGhostsDesc: '避开四个幽灵追击，每条生命都很珍贵',
                ghostBlinky: 'Blinky（追击者）',
                ghostBlinkyDesc: '红色幽灵，直接追踪你的位置',
                ghostPinky: 'Pinky（伏击者）',
                ghostPinkyDesc: '粉色幽灵，预测你的前方位置',
                ghostInky: 'Inky（变化者）',
                ghostInkyDesc: '青色幽灵，行动难以预测',
                ghostClyde: 'Clyde（游荡者）',
                ghostClydeDesc: '橙色幽灵，时近时远难以捉摸',
                scoreRulesTitle: '🎯 评分规则',
                dotScoreName: '普通豆子',
                dotScoreValue: '+10 分',
                pelletScoreName: '能量豆子',
                pelletScoreValue: '+50 分',
                ghostScoreName: '吃掉幽灵',
                ghostScoreValue: '+200 分',
                clearLevelScoreName: '清空关卡',
                clearLevelScoreValue: '+500 分',
                gameOverTitle: 'GAME OVER',
                gameOverSubtitle: '游戏结束',
                playAgain: '再玩一次',
                backToMenuBtn: '返回主菜单'
            },
            'Minesweeper': {
                banner: '经典扫雷游戏',
                title: 'Minesweeper',
                desc: '经典扫雷游戏'
            },
            'Sudoku': {
                banner: '经典数独游戏',
                title: 'Sudoku',
                desc: '数独逻辑游戏'
            },
            'Space-Invaders': {
                title: '👾 Space Invaders',
                subtitle: '太空入侵者 - 保卫地球！',
                moveShip: '移动飞船',
                shoot: '发射子弹',
                pauseGame: '暂停游戏',
                startGame: '开始游戏',
                gamePaused: '游戏已暂停',
                pausedHint: '游戏已暂停',
                backToMenu: '返回主菜单',
                quickResume: '按 <kbd>P</kbd> 键快速继续',
                sound: '音效',
                gameRules: '游戏规则',
                controls: '操作控制',
                controlsDesc: '使用 <kbd>←</kbd> <kbd>→</kbd> 方向键控制飞船左右移动',
                shooting: '射击攻击',
                shootingDesc: '按 <kbd>空格</kbd> 键发射子弹消灭外星入侵者',
                goal: '游戏目标',
                goalDesc: '消灭所有外星人进入下一关，获得更高分数',
                warning: '注意事项',
                warningDesc: '不要让外星人到达底部，避开外星人的攻击',
                scoreRules: '💎 得分规则',
                gameOver: '游戏结束',
                gameOverSubtitle: '游戏结束',
                finalScore: '最终得分',
                reachedLevel: '到达关卡',
                newHighScore: '新纪录！',
                playAgain: '再玩一次',
                mainMenu: '主菜单'
            },
                'Tower-Blocks': {
                title: 'Tower Blocks Game',
                floors: '楼层',
                highScore: '最高: ',
                clickToPlace: '点击屏幕或按空格键放置方块',
                gameOver: '游戏结束！',
                builtFloors: '你建造了 {score} 层高楼',
                builtFloorsPrefix: '你建造了 ',
                builtFloorsSuffix: ' 层高楼',
                encouragement: '继续努力，挑战更高！',
                playAgain: '再玩一次',
                subtitle: '堆叠方块，建造最高的塔！',
                quickTips: '快速提示',
                tip1: '完美对齐可获得奖励',
                tip2: '速度会逐渐加快',
                tip3: '挑战你的最高记录',
                ruleGoalTitle: '游戏目标',
                ruleGoalDesc: '堆叠尽可能多的方块，建造最高的塔',
                ruleControlsTitle: '操作方式',
                ruleControlsDesc: '点击屏幕或按空格键放置移动中的方块',
                rulePerfectTitle: '完美对齐',
                rulePerfectDesc1: '如果方块完美对齐，将不会被切割',
                rulePerfectDesc2: '获得完美对齐奖励！',
                ruleCutTitle: '方块切割',
                ruleCutDesc1: '未对齐的部分会被切掉',
                ruleCutDesc2: '剩余部分继续堆叠',
                ruleGameOverTitle: '游戏结束',
                ruleGameOverDesc1: '如果方块完全没有重叠，游戏结束',
                ruleGameOverDesc2: '挑战你的最高分！'
            },
            'Jump-Game': {
                title: '🏃 Jump Game',
                subtitle: '跳跃游戏 - 躲避障碍收集金币',
                jump: '跳跃',
                startGame: '开始游戏',
                gamePaused: '游戏已暂停',
                pausedHint: '游戏已暂停',
                backToMenu: '返回主菜单',
                quickResume: '按 <kbd>P</kbd> 键快速继续',
                sound: '音效',
                gameRules: '游戏规则',
                controls: '操作控制',
                controlsDesc: '按 <kbd>空格</kbd>、<kbd>↑</kbd> 或点击屏幕跳跃',
                avoidObstacles: '躲避障碍',
                avoidObstaclesDesc: '跳过地面上的障碍物，碰到即游戏结束',
                collectCoins: '收集金币',
                collectCoinsDesc: '跳跃收集空中的金币，每个金币 +10 分',
                keepRunning: '持续奔跑',
                keepRunningDesc: '游戏速度会逐渐加快，坚持越久得分越高',
                scoreRules: '💎 得分规则',
                keepRunningScore: '持续奔跑',
                runningScoreValue: '= 1 分/米',
                collectCoinsScore: '收集金币',
                coinsScoreValue: '= 10 分',
                avoidObstaclesScore: '躲避障碍',
                obstacleScoreValue: '= 5 分',
                gameOver: '游戏结束',
                gameOverSubtitle: '游戏结束',
                finalScore: '最终得分',
                coinsCollected: '收集金币',
                distance: '奔跑距离',
                maxCombo: '最大连击',
                newHighScore: '新纪录！',
                playAgain: '再玩一次'
            },
            'Candy-Crush': {
                title: 'Candy Crush Game',
                selectMode: '选择游戏模式',
                endlessMode: '无尽模式',
                endlessModeDesc: '尽情享受，无时间限制',
                timedMode: '限时模式',
                timedModeDesc: '挑战2分钟极限',
                changeMode: '切换模式',
                gameOver: '游戏结束！',
                finalScoreText: '你的得分：{score}',
                playAgain: '再玩一次',
                backToMenu: '返回菜单'
            },
            'Bubble-Shooter': {
                title: '🎯 泡泡龙',
                subtitle: 'Bubble Shooter - 瞄准、发射、消除！',
                scoreLabel: '🎯 分数',
                levelLabel: '🎮 关卡',
                remainingLabel: '🎨 剩余',
                highScoreLabel: '🏆 最高',
                sound: '音效',
                instructionsTitle: '📖 游戏说明',
                rule1: '🖱️ 移动鼠标瞄准，点击发射泡泡',
                rule2: '🎯 3个或以上相同颜色的泡泡会消除',
                rule3: '💎 消除后孤立的泡泡会掉落获得额外分数',
                rule4: '⚡ 连击消除获得加成分数',
                rule5: '🏆 清空所有泡泡进入下一关',
                startTitle: '泡泡龙',
                startSubtitle: 'Bubble Shooter',
                tipsTitle: '🎮 游戏技巧',
                tip1: '• 利用墙壁反弹瞄准难以到达的位置',
                tip2: '• 优先消除顶部的泡泡',
                tip3: '• 计划连击以获得更高分数',
                pausedTitle: '游戏暂停',
                pausedSubtitle: 'Game Paused',
                backToMenu: '返回主菜单',
                gameOver: '游戏结束',
                gameOverSubtitle: 'Game Over',
                statsTitle: '📊 游戏统计',
                finalScoreLabel: '最终分数',
                reachedLevelLabel: '到达关卡',
                poppedBubblesLabel: '消除泡泡',
                maxComboLabel: '最大连击',
                newRecordText: '新纪录！',
                playAgain: '再玩一次'
            },
            'Archery': {
                title: 'Archery Game',
                score: '得分',
                bullseyes: '靶心',
                shots: '射击',
                accuracy: '命中率',
                instructionsTitle: '游戏说明',
                rule1: '按住鼠标左键拉弓',
                rule2: '移动鼠标调整角度和力度',
                rule3: '松开鼠标发射箭矢',
                rule4: '靶心得10分，命中得5分',
                hint: '按住鼠标拉弓，松开发射！',
                restart: '重新开始',
                clearArrows: '清除箭矢'
            },
            'MountBlade': {
                title: '骑马与砍杀',
                hp: '生命值',
                kills: '击杀',
                weapon: '武器',
                allies: '友军',
                enemies: '敌军',
                leader: '敌方将领',
                bow: '弓',
                sword: '剑',
                victory: '胜利！',
                defeat: '战败',
                winDesc: '敌方将领已被击败，战场归你所有！',
                loseDesc: '你倒在了战场上，再接再厉！',
                instructionsTitle: '游戏说明',
                rule1: 'WASD 控制马匹移动，Shift 冲刺',
                rule2: '移动鼠标瞄准，左键拉弓/挥剑',
                rule3: '按 1/2 切换弓与剑',
                rule4: '击败敌方将领即可获胜',
                rule5: '移动端：左侧摇杆控制马头方向，镜头自动跟随，按钮射击/挥砍；滑动右侧可临时转视角',
                mobileWeapon: '当前武器',
                recenterCamera: '镜头回正',
                forwardArrow: '黄色箭头指示马头方向',
                hint: '骑上马背，拉弓挥剑，击败敌方将领！',
                restart: '重新开始',
                clearArrows: '清除箭矢'
            }
        }
    },
    'en': {
        common: {
            backToHub: 'Back to Game Hub',
            score: 'Score',
            highScore: 'High Score',
            newGame: 'New Game',
            restart: 'Restart',
            start: 'Start',
            pause: 'Pause',
            resume: 'Resume',
            help: 'Help',
            howToPlay: 'How to Play',
            rules: 'Rules',
            tips: 'Tips',
            gameOver: 'Game Over',
            victory: 'Victory',
            level: 'Level',
            time: 'Time',
            win: 'Win',
            lose: 'Lose',
            continue: 'Continue',
            tryAgain: 'Try Again',
            nextLevel: 'Next Level',
            prevLevel: 'Previous Level',
            menu: 'Menu',
            settings: 'Settings',
            soundOn: 'Sound On',
            soundOff: 'Sound Off',
            language: 'Language'
        },
        ui: {
            clickOrSpace: 'Click or press Space',
            arrowKeys: 'Use arrow keys',
            touchControls: 'Touch controls',
            avoidObstacles: 'Avoid obstacles',
            collectItems: 'Collect items',
            realTimeScore: 'Real-time Score',
            highScoreRecord: 'High Score Record',
            newRecord: 'New Record Alert',
            localSave: 'Local Save',
            features: 'Game Features',
            howToPlayTitle: 'How to Play',
            goal: 'Goal',
            controls: 'Controls',
            keyboard: 'Keyboard',
            mobile: 'Mobile',
            rulesTitle: 'Rules',
            tipsTitle: 'Tips'
        },
        specific: {
            '2048': {
                banner: 'Classic Puzzle Game',
                title: '2048',
                desc: 'Merge same numbers, reach 2048!',
                helpTitle: '📖 How to Play',
                goal: 'Merge same number tiles to reach 2048!',
                controlsKey: 'Keyboard: Use arrow keys ⬆️ ⬇️ ⬅️ ➡️',
                controlsMobile: 'Mobile: Tap direction buttons at bottom',
                rules1: 'All tiles slide in direction of move',
                rules2: 'Same number tiles merge when colliding',
                rules3: 'Merged number equals sum of both',
                rules4: 'New tile (2 or 4) spawns after each move',
                rules5: 'Game ends when no moves left',
                tip1: 'Keep big numbers in a corner',
                tip2: 'Maintain tile order',
                tip3: 'Avoid spreading tiles',
                tip4: 'Plan moves in advance'
            },
            'Flappy-Bird': {
                banner: 'Classic Flappy Bird',
                title: 'Flappy Bird',
                desc: 'Click or press Space to control the bird',
                control: 'Click screen or press Space to control',
                goal: 'Avoid pipes, fly further!'
            },
            'Breakout': {
                banner: 'Classic Brick Breaker',
                title: 'Breakout',
                desc: 'Break the bricks',
                control: 'Mouse or keyboard controls'
            },
            'Snake': {
                banner: 'Classic Snake Game',
                title: 'Snake Game',
                subtitle: 'Eat, grow, and survive!',
                difficulty: 'Difficulty',
                statistics: 'Statistics',
                score: 'Score',
                length: 'Length',
                best: 'Best',
                resetStats: 'Reset Stats',
                resetStatsTitle: 'Reset all statistics',
                playAgain: 'Play Again',
                difficulty: {
                    easy: 'Easy',
                    easySpeed: 'Slow',
                    medium: 'Medium',
                    mediumSpeed: 'Normal',
                    hard: 'Hard',
                    hardSpeed: 'Fast'
                },
                stats: {
                    gamesPlayed: 'Games Played',
                    highestScore: 'Highest Score',
                    totalFoodEaten: 'Total Food Eaten'
                },
                overlay: {
                    start: 'Click or press Space to start',
                    hint: 'Snake will auto-move | Use arrow keys to control'
                },
                gameOver: {
                    title: 'Game Over!',
                    score: 'Score',
                    length: 'Length',
                    message: 'Better luck next time!'
                }
            },
            'Tetris': {
                banner: 'Classic Tetris',
                title: 'Tetris',
                desc: 'Classic block puzzle game',
                rulesBtn: 'Rules',
                clickToStart: 'Click to Start Game',
                nextPiece: 'Next Piece',
                gameOver: 'Game Over',
                control: {
                    move: 'Move',
                    rotate: 'Rotate',
                    drop: 'Drop'
                },
                stats: {
                    level: 'Level',
                    lines: 'Lines',
                    score: 'Score',
                    time: 'Time'
                },
                btn: {
                    start: 'Start Game',
                    pause: 'Pause',
                    restart: 'Restart',
                    playAgain: 'Play Again'
                },
                tip: {
                    esc: 'Pause/Resume',
                    space: 'Hard Drop'
                },
                rules: {
                    title: 'Game Rules',
                    controlsTitle: 'Controls',
                    moveLeftRight: 'Move piece left/right',
                    rotate: 'Rotate piece',
                    softDrop: 'Soft drop',
                    hardDrop: 'Hard drop',
                    pauseResume: 'Pause/Resume game',
                    objectiveTitle: 'Game Objective',
                    obj1: 'Fill a complete row to clear it',
                    obj2: 'Clear multiple rows simultaneously for bonus points',
                    obj3: 'Speed increases as level goes up',
                    obj4: 'Game ends when pieces reach the top',
                    scoringTitle: 'Scoring',
                    score1: 'Clear 1 line: 100 points',
                    score2: 'Clear 2 lines: 300 points',
                    score3: 'Clear 3 lines: 500 points',
                    score4: 'Clear 4 lines: 800 points (Tetris!)'
                },
                final: {
                    score: 'Final Score',
                    lines: 'Lines Cleared',
                    time: 'Game Time',
                    level: 'Highest Level'
                }
            },
            'Pac-Man': {
                banner: 'Classic Pac-Man',
                title: '🟡 PAC-MAN',
                subtitle: 'Classic Arcade Game - Collect dots, avoid ghosts, challenge your limits!',
                startTitle: 'PAC-MAN',
                startSubtitle: 'Ready to start a classic arcade adventure?',
                startHint: 'Collect all dots, avoid ghosts!',
                startGame: 'Start Game',
                paused: 'PAUSED',
                pausedSubtitle: 'Game Paused',
                resumeGame: 'Resume Game',
                backToMenu: 'Back to Menu',
                pauseTip: 'Press <kbd>P</kbd> to quickly resume',
                pause: 'Pause',
                sound: 'Sound',
                gameRules: 'GAME RULES',
                controlsTitle: 'Controls',
                controlsDesc: 'Use arrow keys <kbd>↑</kbd> <kbd>↓</kbd> <kbd>←</kbd> <kbd>→</kbd> or <kbd>WASD</kbd> to move Pac-Man',
                collectDotsTitle: 'Collect Dots',
                collectDotsDesc: 'Eat all the small dots to score, complete them to advance to the next level',
                powerPelletTitle: 'Power Pellets',
                powerPelletDesc: 'Eat large pellets to briefly counterattack ghosts and earn bonus points',
                avoidGhostsTitle: 'Avoid Ghosts',
                avoidGhostsDesc: 'Evade the four ghost pursuers, every life is precious',
                ghostBlinky: 'Blinky (Chaser)',
                ghostBlinkyDesc: 'Red ghost, directly tracks your position',
                ghostPinky: 'Pinky (Ambusher)',
                ghostPinkyDesc: 'Pink ghost, predicts your position ahead',
                ghostInky: 'Inky (Fickle)',
                ghostInkyDesc: 'Cyan ghost, unpredictable movement',
                ghostClyde: 'Clyde (Wanderer)',
                ghostClydeDesc: 'Orange ghost, comes and goes unpredictably',
                scoreRulesTitle: '🎯 Scoring Rules',
                dotScoreName: 'Regular Dot',
                dotScoreValue: '+10 pts',
                pelletScoreName: 'Power Pellet',
                pelletScoreValue: '+50 pts',
                ghostScoreName: 'Eat Ghost',
                ghostScoreValue: '+200 pts',
                clearLevelScoreName: 'Clear Level',
                clearLevelScoreValue: '+500 pts',
                gameOverTitle: 'GAME OVER',
                gameOverSubtitle: 'Game Over',
                playAgain: 'Play Again',
                backToMenuBtn: 'Back to Menu'
            },
            'Minesweeper': {
                banner: 'Classic Minesweeper',
                title: 'Minesweeper',
                desc: 'Classic minesweeper game'
            },
            'Sudoku': {
                banner: 'Classic Sudoku',
                title: 'Sudoku',
                desc: 'Sudoku logic game'
            },
            'Space-Invaders': {
                title: '👾 Space Invaders',
                subtitle: 'Space Invaders - Defend Earth!',
                moveShip: 'Move Ship',
                shoot: 'Fire Bullet',
                pauseGame: 'Pause Game',
                startGame: 'Start Game',
                gamePaused: 'GAME PAUSED',
                pausedHint: 'Game Paused',
                backToMenu: 'Back to Menu',
                quickResume: 'Press <kbd>P</kbd> to resume quickly',
                sound: 'Sound',
                gameRules: 'GAME RULES',
                controls: 'Controls',
                controlsDesc: 'Use <kbd>←</kbd> <kbd>→</kbd> arrow keys to move the ship left and right',
                shooting: 'Shooting Attack',
                shootingDesc: 'Press <kbd>Space</kbd> to fire bullets and destroy alien invaders',
                goal: 'Game Goal',
                goalDesc: 'Destroy all aliens to advance to the next level and get higher scores',
                warning: 'Warning',
                warningDesc: "Don't let aliens reach the bottom, avoid their attacks",
                scoreRules: '💎 Score Rules',
                gameOver: 'GAME OVER',
                gameOverSubtitle: 'Game Over',
                finalScore: 'FINAL SCORE',
                reachedLevel: 'REACHED LEVEL',
                newHighScore: 'NEW HIGH SCORE!',
                playAgain: 'PLAY AGAIN',
                mainMenu: 'MAIN MENU'
            },
                'Tower-Blocks': {
                title: 'Tower Blocks Game',
                floors: 'Floors',
                highScore: 'Best: ',
                clickToPlace: 'Tap screen or press Space to place block',
                gameOver: 'Game Over!',
                builtFloors: 'You built {score} floors!',
                builtFloorsPrefix: 'You built ',
                builtFloorsSuffix: ' floors!',
                encouragement: 'Keep trying, go higher!',
                playAgain: 'Play Again',
                subtitle: 'Stack blocks, build the highest tower!',
                quickTips: 'Quick Tips',
                tip1: 'Perfect alignment earns bonus points',
                tip2: 'Speed increases gradually',
                tip3: 'Challenge your high score record',
                ruleGoalTitle: 'Game Goal',
                ruleGoalDesc: 'Stack as many blocks as possible, build the tallest tower',
                ruleControlsTitle: 'Controls',
                ruleControlsDesc: 'Tap screen or press Space to place the moving block',
                rulePerfectTitle: 'Perfect Alignment',
                rulePerfectDesc1: 'If the block is perfectly aligned, it won\'t be cut',
                rulePerfectDesc2: 'Get perfect alignment bonus!',
                ruleCutTitle: 'Block Cutting',
                ruleCutDesc1: 'Misaligned parts will be cut off',
                ruleCutDesc2: 'Remaining part continues stacking',
                ruleGameOverTitle: 'Game Over',
                ruleGameOverDesc1: 'If blocks have no overlap at all, game over',
                ruleGameOverDesc2: 'Challenge your best score!'
            },
            'Jump-Game': {
                title: '🏃 Jump Game',
                subtitle: 'Jump Game - Dodge obstacles, collect coins!',
                jump: 'Jump',
                startGame: 'START GAME',
                gamePaused: 'GAME PAUSED',
                pausedHint: 'Game Paused',
                backToMenu: 'Back to Menu',
                quickResume: 'Press <kbd>P</kbd> to resume quickly',
                sound: 'Sound',
                gameRules: 'GAME RULES',
                controls: 'Controls',
                controlsDesc: 'Press <kbd>Space</kbd>, <kbd>↑</kbd> or tap screen to jump',
                avoidObstacles: 'Dodge Obstacles',
                avoidObstaclesDesc: 'Jump over obstacles on the ground, collision ends the game',
                collectCoins: 'Collect Coins',
                collectCoinsDesc: 'Jump to collect coins in the air, each coin +10 points',
                keepRunning: 'Keep Running',
                keepRunningDesc: 'Game speed gradually increases, survive longer for higher scores',
                scoreRules: '💎 Score Rules',
                keepRunningScore: 'Keep Running',
                runningScoreValue: '= 1 pt/m',
                collectCoinsScore: 'Collect Coins',
                coinsScoreValue: '= 10 pts',
                avoidObstaclesScore: 'Dodge Obstacles',
                obstacleScoreValue: '= 5 pts',
                gameOver: 'GAME OVER',
                gameOverSubtitle: 'Game Over',
                finalScore: 'FINAL SCORE',
                coinsCollected: 'COINS COLLECTED',
                distance: 'DISTANCE',
                maxCombo: 'MAX COMBO',
                newHighScore: 'NEW HIGH SCORE!',
                playAgain: 'Try Again'
            },
            'Candy-Crush': {
                title: 'Candy Crush Game',
                selectMode: 'Select Game Mode',
                endlessMode: 'Endless Mode',
                endlessModeDesc: 'Enjoy freely, no time limit',
                timedMode: 'Timed Mode',
                timedModeDesc: 'Challenge your limits in 2 minutes',
                changeMode: 'Switch Mode',
                gameOver: 'Game Over!',
                finalScoreText: 'Your score: {score}',
                playAgain: 'Play Again',
                backToMenu: 'Back to Menu'
            },
            'Bubble-Shooter': {
                title: '🎯 Bubble Shooter',
                subtitle: 'Bubble Shooter - Aim, Shoot, Pop!',
                scoreLabel: '🎯 Score',
                levelLabel: '🎮 Level',
                remainingLabel: '🎨 Left',
                highScoreLabel: '🏆 Best',
                sound: 'Sound',
                instructionsTitle: '📖 How to Play',
                rule1: '🖱️ Move mouse to aim, click to shoot bubble',
                rule2: '🎯 3 or more same-colored bubbles will pop',
                rule3: '💎 Isolated bubbles after popping fall for bonus points',
                rule4: '⚡ Combo pops earn score multipliers',
                rule5: '🏆 Clear all bubbles to advance to next level',
                startTitle: 'Bubble Shooter',
                startSubtitle: 'Bubble Shooter',
                tipsTitle: '🎮 Tips',
                tip1: '• Use wall bounces to reach hard-to-reach spots',
                tip2: '• Prioritize popping top bubbles first',
                tip3: '• Plan combos for higher scores',
                pausedTitle: 'Paused',
                pausedSubtitle: 'Game Paused',
                backToMenu: 'Back to Menu',
                gameOver: 'Game Over',
                gameOverSubtitle: 'Game Over',
                statsTitle: '📊 Statistics',
                finalScoreLabel: 'Final Score',
                reachedLevelLabel: 'Level Reached',
                poppedBubblesLabel: 'Bubbles Popped',
                maxComboLabel: 'Max Combo',
                newRecordText: 'New Record!',
                playAgain: 'Play Again'
            },
            'Archery': {
                title: 'Archery Game',
                score: 'Score',
                bullseyes: 'Bullseyes',
                shots: 'Shots',
                accuracy: 'Accuracy',
                instructionsTitle: 'How to Play',
                rule1: 'Hold mouse button to draw bow',
                rule2: 'Move mouse to adjust angle and power',
                rule3: 'Release mouse to shoot arrow',
                rule4: 'Bullseye = 10 pts, Hit = 5 pts',
                hint: 'Hold mouse to draw, release to shoot!',
                restart: 'Restart',
                clearArrows: 'Clear Arrows'
            },
            'MountBlade': {
                title: 'Mount & Blade',
                hp: 'HP',
                kills: 'Kills',
                weapon: 'Weapon',
                allies: 'Allies',
                enemies: 'Enemies',
                leader: 'Enemy Leader',
                bow: 'Bow',
                sword: 'Sword',
                victory: 'Victory!',
                defeat: 'Defeated',
                winDesc: 'The enemy leader has fallen. The battlefield is yours!',
                loseDesc: 'You fell in battle. Try again!',
                instructionsTitle: 'How to Play',
                rule1: 'WASD to move horse, Shift to sprint',
                rule2: 'Mouse to aim, left click to draw bow / swing sword',
                rule3: 'Press 1/2 to switch bow and sword',
                rule4: 'Defeat the enemy leader to win',
                rule5: 'Mobile: left joystick steers the horse, camera auto-follows, buttons to shoot/slash; drag right side to look around',
                mobileWeapon: 'Weapon',
                recenterCamera: 'Recenter',
                forwardArrow: 'The yellow arrow shows where the horse is facing',
                hint: 'Mount up, draw your bow or swing your blade, and defeat the enemy leader!',
                restart: 'Restart',
                clearArrows: 'Clear Arrows'
            }
        }
    }
};


// ---- 语言切换器：统一改成紧凑小胶囊（覆盖各游戏页各自的大白条样式）----
(function () {
  function inject() {
    if (document.getElementById('lang-switcher-compact')) return;
    var st = document.createElement('style');
    st.id = 'lang-switcher-compact';
    st.textContent = [
      '.lang-switcher{display:inline-flex!important;align-items:center!important;gap:2px!important;',
      'padding:2px!important;height:auto!important;width:auto!important;max-width:104px!important;',
      'border-radius:12px!important;background:rgba(15,23,42,.66)!important;',
      'border:1px solid rgba(255,255,255,.18)!important;box-shadow:none!important;backdrop-filter:blur(8px)!important}',
      '.lang-btn{display:inline-flex!important;align-items:center!important;justify-content:center!important;gap:3px!important;',
      'height:22px!important;min-width:0!important;padding:0 7px!important;margin:0!important;border:0!important;',
      'border-radius:10px!important;background:transparent!important;color:#cfc9e2!important;',
      'font-size:11px!important;line-height:22px!important;font-weight:600!important;cursor:pointer!important}',
      '.lang-btn.active{background:#7C6CFF!important;color:#fff!important}',
      '.lang-btn:hover{background:rgba(255,255,255,.12)!important}',
      '.lang-flag{font-size:12px!important;line-height:1!important}',
      '.lang-text{font-size:10px!important;line-height:1!important;opacity:.85!important}',
      '.lang-btn{width:auto!important;min-width:34px!important;padding:0 6px!important}',
      '.lang-flag svg{width:16px!important;height:11px!important}'
    ].join('');
    (document.head || document.documentElement).appendChild(st);

  // 语言切换器：用矢量国旗图标替代 emoji（Windows/部分安卓上 emoji 国旗会显示成 CN/US 文字）
  var FLAG_SVG = {
    'zh-CN': '<svg viewBox="0 0 30 20" width="18" height="12" style="display:block" aria-hidden="true">'
      + '<rect width="30" height="20" fill="#DE2910"/>'
      + '<path d="M6 4.6l.85 2.6 2.75.02-2.2 1.62.82 2.6-2.22-1.6-2.22 1.6.82-2.6-2.2-1.62 2.75-.02z" fill="#FFDE00"/>'
      + '<circle cx="11.6" cy="3.4" r=".8" fill="#FFDE00"/><circle cx="13.4" cy="5.2" r=".8" fill="#FFDE00"/>'
      + '<circle cx="13.4" cy="7.6" r=".8" fill="#FFDE00"/><circle cx="11.6" cy="9.4" r=".8" fill="#FFDE00"/>'
      + '</svg>',
    'en': '<svg viewBox="0 0 30 20" width="18" height="12" style="display:block" aria-hidden="true">'
      + '<rect width="30" height="20" fill="#fff"/>'
      + '<g fill="#B22234"><rect y="0" width="30" height="1.54"/><rect y="3.08" width="30" height="1.54"/>'
      + '<rect y="6.16" width="30" height="1.54"/><rect y="9.24" width="30" height="1.54"/>'
      + '<rect y="12.32" width="30" height="1.54"/><rect y="15.4" width="30" height="1.54"/></g>'
      + '<rect width="13" height="10.77" fill="#3C3B6E"/>'
      + '<g fill="#fff"><circle cx="2.2" cy="2.2" r=".55"/><circle cx="5.2" cy="2.2" r=".55"/><circle cx="8.2" cy="2.2" r=".55"/>'
      + '<circle cx="11.2" cy="2.2" r=".55"/><circle cx="3.7" cy="4.4" r=".55"/><circle cx="6.7" cy="4.4" r=".55"/>'
      + '<circle cx="9.7" cy="4.4" r=".55"/><circle cx="2.2" cy="6.6" r=".55"/><circle cx="5.2" cy="6.6" r=".55"/>'
      + '<circle cx="8.2" cy="6.6" r=".55"/><circle cx="11.2" cy="6.6" r=".55"/><circle cx="3.7" cy="8.8" r=".55"/>'
      + '<circle cx="6.7" cy="8.8" r=".55"/><circle cx="9.7" cy="8.8" r=".55"/></g></svg>'
  };
  function decorateLangFlags() {
    document.querySelectorAll('.lang-btn').forEach(function (btn) {
      var code = btn.getAttribute('data-lang') === 'zh-CN' ? 'zh-CN' : 'en';
      var flag = btn.querySelector('.lang-flag');
      if (!flag || flag.getAttribute('data-svg') === code) return;
      flag.innerHTML = FLAG_SVG[code];
      flag.setAttribute('data-svg', code);
      var txt = btn.querySelector('.lang-text');
      if (txt) txt.textContent = code === 'zh-CN' ? '中' : 'EN';
      if (!btn.getAttribute('aria-label')) btn.setAttribute('aria-label', code === 'zh-CN' ? '切换中文' : 'Switch to English');
    });
  }

    decorateLangFlags();
    setTimeout(decorateLangFlags, 300);
    document.addEventListener('DOMContentLoaded', decorateLangFlags);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inject);
  else inject();
})();

class GameI18n {
    constructor(options = {}) {
        const urlLang = new URLSearchParams(window.location.search).get('lang');
        this.currentLang = urlLang || localStorage.getItem('AIGameHub-lang') || this.detectLanguage();
        this.translations = GAME_TRANSLATIONS;
        this.availableLangs = ['zh-CN', 'en'];
        this.gameName = options.gameName || '';
    }

    detectLanguage() {
        // SEO：无用户主动选择时默认英文，保证 Google 抓取英文内容与英文 meta（欧美流量）
        return 'en';
    }

    t(key, fallback = '') {
        const keys = key.split('.');
        let value = this.translations[this.currentLang];
        
        for (const k of keys) {
            if (value && typeof value === 'object') {
                value = value[k];
            } else {
                return fallback;
            }
        }
        
        return value || fallback;
    }

    setLanguage(lang) {
        if (!this.availableLangs.includes(lang)) {
            lang = 'en';
        }
        
        this.currentLang = lang;
        localStorage.setItem('AIGameHub-lang', lang);
        this.render();
    }

    render() {
        document.querySelectorAll('[data-i18n]').forEach(el => {
            const key = el.getAttribute('data-i18n');
            const translation = this.t(key);
            if (translation) {
                el.textContent = translation;
            }
        });

        document.querySelectorAll('[data-i18n-attr]').forEach(el => {
            const attr = el.getAttribute('data-i18n-attr');
            const key = el.getAttribute('data-i18n');
            const translation = this.t(key);
            if (translation && attr) {
                el.setAttribute(attr, translation);
            }
        });

        // 切换语言时同步更新 SEO meta（title / description / og / twitter）
        if (window.GAME_META && window.GAME_META[this.currentLang]) {
            const m = window.GAME_META[this.currentLang];
            if (m.title) document.title = m.title;
            const setMeta = (sel, val) => {
                const el = document.querySelector(sel);
                if (el && val) el.setAttribute('content', val);
            };
            setMeta('meta[name="description"]', m.description);
            setMeta('meta[name="title"]', m.title);
            setMeta('meta[property="og:title"]', m.title);
            setMeta('meta[property="og:description"]', m.description);
            setMeta('meta[name="twitter:title"]', m.title);
            setMeta('meta[name="twitter:description"]', m.description);
        }

        document.documentElement.lang = this.currentLang;
        document.querySelectorAll('.lang-btn').forEach(btn => {
            btn.classList.toggle('active', btn.dataset.lang === this.currentLang);
        });
    }

    bindEvents() {
        document.querySelectorAll('.lang-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                this.setLanguage(btn.dataset.lang);
            });
        });
    }

    init() {
        this.render();
        this.bindEvents();
    }
}

// ---- 补齐三个样板游戏页缺失的文案键（语言切换后才有内容可切）----
(function () {
  var EXTRA = {
    'zh-CN': {
      ui: { score: '分数', highScore: '最高分', health: '生命', startGame: '开始游戏', difficultyRamp: '难度递增' },
      'specific': {
        'Pirate-Raid': {
          title: '海盗突袭',
          desc: '驾驶小艇在海上作战，击沉敌船并击败关底首领。',
          feature1: '分波推进', feature2: '舰炮升级', feature3: '首领战',
          keyboard: '键盘：WASD 移动，鼠标瞄准射击',
          touch: '触屏：左侧摇杆移动，右侧按钮射击',
          speed: '节奏会越来越快'
        },
        'MountBlade': { attack: '攻击', sprint: '冲刺' },
        'Sokoban': { title: '推箱子' }
      },
      sokoban: {
        allComplete: '全部通关', allCompleteMsg: '你已通关所有关卡，试着用更少步数完成吧！',
        backToFirst: '回到第一关', bestRecord: '最佳记录', closeLevelSelect: '关闭选关',
        remainingBoxes: '剩余箱子', replay: '重玩',
        ruleControls: '操作方式', ruleGoal: '游戏目标', ruleMobile: '手机操作',
        rulePush1: '只能推，不能拉', rulePush2: '一次只能推动一个箱子', rulePush3: '把箱子推到目标点即过关',
        rulePushTitle: '推箱子规则', selectLevel: '选择关卡', steps: '步数',
        tip1: '先想好路线再动手', tip2: '别把箱子推进死角', tip3: '走错了就用撤销重来',
        undo: '撤销', victoryMsg: '过关！'
      }
    },
    'en': {
      ui: { score: 'Score', highScore: 'Best', health: 'Health', startGame: 'Start Game', difficultyRamp: 'Difficulty ramps up' },
      'specific': {
        'Pirate-Raid': {
          title: 'Pirate Raid',
          desc: 'Sail the seas, sink enemy ships and beat the boss at the end of each run.',
          feature1: 'Wave progression', feature2: 'Cannon upgrades', feature3: 'Boss fights',
          keyboard: 'Keyboard: WASD to move, mouse to aim and fire',
          touch: 'Touch: left stick to move, buttons to fire',
          speed: 'The pace keeps speeding up'
        },
        'MountBlade': { attack: 'Attack', sprint: 'Sprint' },
        'Sokoban': { title: 'Sokoban' }
      },
      sokoban: {
        allComplete: 'All Levels Cleared', allCompleteMsg: 'You cleared every level. Now try it in fewer moves!',
        backToFirst: 'Back to Level 1', bestRecord: 'Best Record', closeLevelSelect: 'Close Level Select',
        remainingBoxes: 'Boxes Left', replay: 'Replay',
        ruleControls: 'Controls', ruleGoal: 'Goal', ruleMobile: 'On Mobile',
        rulePush1: 'Push only, never pull', rulePush2: 'One box at a time', rulePush3: 'Put every box on a target to clear the level',
        rulePushTitle: 'Sokoban Rules', selectLevel: 'Select Level', steps: 'Moves',
        tip1: 'Plan the route before you move', tip2: "Don't push boxes into corners", tip3: 'Use undo to retry',
        undo: 'Undo', victoryMsg: 'Level cleared!'
      }
    }
  };
  function merge(dst, src) {
    Object.keys(src).forEach(function (k) {
      if (src[k] && typeof src[k] === 'object' && !Array.isArray(src[k])) {
        dst[k] = dst[k] || {};
        merge(dst[k], src[k]);
      } else {
        dst[k] = src[k];
      }
    });
  }
  merge(GAME_TRANSLATIONS['zh-CN'], EXTRA['zh-CN']);
  merge(GAME_TRANSLATIONS['en'], EXTRA['en']);
})();
