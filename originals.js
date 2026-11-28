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
  "woju": {
    title: "活在这个城市的成本",
    style: "文学随笔式",
    date: "2026-11-01",
    series: "《蜗居》七题",
    part: 0,
    partLabel: "总论"
  },
  "woju-haiping": {
    title: "那就让妈妈抱我吧",
    style: "文学随笔式",
    date: "2026-11-01",
    filmId: "woju",
    series: "《蜗居》七题",
    part: 1,
    partLabel: "郭海萍篇",
    blurb: "女儿跟房子是一体的——一个母亲用产权证证明爱，却先把女儿送走了。冉冉选的惩罚，是让妈妈抱。"
  },
  "woju-haizao": {
    title: "一条是结婚，一条是死掉",
    style: "文学随笔式",
    date: "2026-11-01",
    filmId: "woju",
    series: "《蜗居》七题",
    part: 3,
    partLabel: "郭海藻篇",
    blurb: "哈根达斯门口的女孩，如何一步步走进那间客厅。卖身钱越拿越脏，赎价叫人被洗净——何西阿的第三条路。"
  },
  "woju-songsiming": {
    title: "人永远不要做自己不擅长的事",
    style: "文学随笔式",
    date: "2026-11-01",
    filmId: "woju",
    series: "《蜗居》七题",
    part: 5,
    partLabel: "宋思明篇",
    blurb: "江州最会变出解决办法的人，是一个假的救主。他讲的伽罗瓦的故事，是他自己的预言。"
  },
  "woju-xiaobei": {
    title: "我放不下",
    style: "文学随笔式",
    date: "2026-11-01",
    filmId: "woju",
    series: "《蜗居》七题",
    part: 4,
    partLabel: "小贝篇",
    blurb: "雨中撑伞跑来的男孩，后来在雨中转身跑开。他放不下她，也放不下那辆车——人的饶恕是会用完的。"
  },
  "woju-suchun": {
    title: "男人是铜，女人是锈",
    style: "文学随笔式",
    date: "2026-11-01",
    filmId: "woju",
    series: "《蜗居》七题",
    part: 2,
    partLabel: "苏淳篇",
    blurb: "全剧挨骂最多的“没出息”男人，却是唯一嗅到焦糊味的人：一盘饺子，一家网店，一尊退回去的金佛。"
  },
  "woju-songtaitai": {
    title: "到头来把成果拱手相让",
    style: "文学随笔式",
    date: "2026-11-01",
    filmId: "woju",
    series: "《蜗居》七题",
    part: 6,
    partLabel: "宋太太篇",
    blurb: "一个没有名字的女人，一辈子舍不得，最后在另一个女人的客厅里看见了自己的梦——浪子故事里的大儿子。"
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
  }
};

if (typeof window !== "undefined") window.ORIGINALS = ORIGINALS;
