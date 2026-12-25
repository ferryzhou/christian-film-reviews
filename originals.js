// 本站自撰影评注册表
// 正文存于 original-reviews/<filmId>.md（Markdown，YAML front matter），
// 此处仅登记元信息，供首页徽标与电影页"本站影评"板块同步渲染。
// 由 .claude/skills/write-film-review 在写完影评后维护，title 须与 md 文件内标题一致。

const ORIGINALS = {
  "zhiqingchun": {
    title: "我们都爱自己，胜过爱爱情",
    style: "文学随笔式",
    date: "2026-08-13"
  },
  "xiaoshenke-de-jiushu": {
    title: "得救之道，就在其中",
    style: "文学随笔式",
    date: "2026-08-19"
  },
  "miyang": {
    title: "你看见了吗",
    style: "文学随笔式",
    date: "2026-08-20"
  },
  "agan-zhengzhuan": {
    title: "他和上帝讲和了",
    style: "文学随笔式",
    date: "2026-08-21"
  },
  "twelve-angry-men": {
    title: "慢慢地动怒",
    style: "文学随笔式",
    date: "2026-08-21"
  },
  "xunmeng-huanyouji": {
    title: "请记得我",
    style: "文学随笔式",
    date: "2026-08-21"
  },
  "jianyuzhe": {
    title: "这是给我的",
    style: "文学随笔式",
    date: "2026-08-21"
  },
  "diqi-fengyin": {
    title: "我要知识，不是信仰",
    style: "文学随笔式",
    date: "2026-08-22"
  },
  "xinling-qilv": {
    title: "这就是海洋",
    style: "文学随笔式",
    date: "2026-08-22"
  },
  "qianli-zou-danqi": {
    title: "面具下的脸",
    style: "文学随笔式",
    date: "2026-08-22"
  },
  "shaonian-pi": {
    title: "你更喜欢哪个故事？",
    style: "文学随笔式",
    date: "2026-08-23"
  },
  "xindele-de-mingdan": {
    title: "名单就是生命",
    style: "文学随笔式",
    date: "2026-08-23"
  },
  "haishang-piano": {
    title: "上帝的键盘",
    style: "文学随笔式",
    date: "2026-08-24"
  },
  "lvpishu": {
    title: "那我到底是谁",
    style: "文学随笔式",
    date: "2026-08-24"
  },
  "wobushi-yaoshen": {
    title: "他有什么罪",
    style: "文学随笔式",
    date: "2026-08-25"
  },
  "wuwen-xidong": {
    title: "给你托底的人",
    style: "文学随笔式",
    date: "2026-09-05"
  },
  "chumen-de-shijie": {
    title: "祝你早安，午安，晚安",
    style: "文学随笔式",
    date: "2026-09-05"
  },
  "shiziwang": {
    title: "记住你是谁",
    style: "文学随笔式",
    date: "2026-09-12"
  },
  "fangniuban-de-chuntian": {
    title: "池塘之底",
    style: "文学随笔式",
    date: "2026-09-16"
  },
  "meili-rensheng": {
    title: "早安，公主",
    style: "文学随笔式",
    date: "2026-09-17"
  },
  "xuezhan-gangyaoling": {
    title: "让我再救一个",
    style: "文学随笔式",
    date: "2026-09-18"
  },
  "shenme-yisi-fufu": {
    title: "你到底什么意思",
    style: "文学随笔式",
    date: "2026-10-18"
  },
  "woju-haizao": {
    title: "一条是结婚，一条是死掉",
    style: "文学随笔式",
    date: "2026-11-01",
    filmId: "woju",
    series: "《蜗居》二题",
    part: 1,
    partLabel: "郭海藻篇",
    blurb: "哈根达斯门口的女孩，如何一步步走进那间客厅。卖身钱越拿越脏，赎价叫人被洗净——何西阿的第三条路。"
  },
  "woju-xiaobei": {
    title: "我放不下",
    style: "文学随笔式",
    date: "2026-11-01",
    filmId: "woju",
    series: "《蜗居》二题",
    part: 2,
    partLabel: "小贝篇",
    blurb: "雨中撑伞跑来的男孩，后来在雨中转身跑开。他放不下她，也放不下那辆车——人的饶恕是会用完的。"
  },
  "changan-de-lizhi": {
    title: "倒在距离终点多远的地方",
    style: "文学随笔式",
    date: "2026-11-22"
  },
  "xitai": {
    title: "没改就对了",
    style: "文学随笔式",
    date: "2026-11-27"
  },
  "beican-shijie-2026": {
    title: "只要世间尚有愚昧与痛苦",
    style: "文学随笔式",
    date: "2026-12-13",
    series: "《悲惨世界》（2026）二题",
    part: 1,
    partLabel: "苦难与光篇",
    blurb: "从老年珂赛特的回望读雨果的“愚昧与痛苦”：不低估任何一份照进黑暗的善意，大光已照进死荫之地。"
  },
  "beican-shijie-2026-hehao": {
    title: "贫穷不妨碍一个人当母亲",
    style: "文学随笔式",
    date: "2026-12-19",
    filmId: "beican-shijie-2026",
    series: "《悲惨世界》（2026）二题",
    part: 2,
    partLabel: "关系与和好篇",
    blurb: "同样出身贫苦的沙威与冉·阿让，为何隔着一条塞纳河的生死？破碎的人与人关系才是最悲惨的事，而基督来叫人与神和好、彼此和好。"
  },
  "huanyinglai-longcanguan": {
    title: "好好吃饭，比啥都强",
    style: "文学随笔式",
    date: "2026-12-22"
  },
  "gongyuan-yuannian": {
    title: "你所惧怕的，正是他",
    style: "文学随笔式",
    date: "2026-12-23"
  },
  "keneng-de-ai": {
    title: "我在试着爱他们",
    style: "文学随笔式",
    date: "2026-12-24",
    series: "《可能的爱》系列",
    part: 0,
    partLabel: "总论",
    blurb: "从十诫第十诫“不可贪恋”读两对夫妻隔着玻璃的彼此艳羡：当人心先被那位躺在马槽里、永不撇下我们的主喂饱，爱才不再为了索取。"
  },
  "keneng-de-ai-hoseok": {
    title: "刚才一个人喝的时候，酒苦得很",
    style: "人物独白",
    date: "2026-12-24",
    filmId: "keneng-de-ai",
    series: "《可能的爱》系列",
    part: 1,
    partLabel: "崔浩锡篇",
    blurb: "被裁焊工崔浩锡的第一人称独白：从屋顶上退潮般的背影、窗外那十根生日蜡烛，到深夜院中石桌上终于回甘的一杯烧酒。"
  },
  "keneng-de-ai-miok": {
    title: "好像变成了另一个人",
    style: "人物独白",
    date: "2026-12-24",
    filmId: "keneng-de-ai",
    series: "《可能的爱》系列",
    part: 2,
    partLabel: "安美玉篇",
    blurb: "安美玉的第一人称独白：从露珠草地上的青苹果、滚进豪车底下的婚戒，到海滩上的彻底清醒与最终没按下去的发送键。"
  },
  "keneng-de-ai-reality": {
    title: "明天还是下雨了",
    style: "文学随笔式",
    date: "2026-12-24",
    filmId: "keneng-de-ai",
    series: "《可能的爱》系列",
    part: 3,
    partLabel: "现实篇",
    blurb: "银幕之外的十余年雨季：从真实原型崔成国与薛京爱，看现实中的“浩锡们”“美玉们”与“小铁们”，以及那位不折断压伤芦苇的主。"
  }
};

if (typeof window !== "undefined") window.ORIGINALS = ORIGINALS;
