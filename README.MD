2602project
name：lixingjian
id：50025000
email：xli807@connect.hkust-gz.edu.cn
environment：python3
输入文件 (Input File)：test_file.txt
输出文件 (Output File):output.txt
主要实现 (Implementation Details)

AVL 树 (`AVLTree`): 用于存储产品数据，以 `ProductID` 作为键。实现了自平衡机制，支持 O(log N) 复杂度的插入、删除和查找。
Boyer-Moore 算法 (`bm_search`):用于 `RANGE_PATTERN` 查询中的字符串模式匹配，以提高描述文本的搜索效率。
范围查询: 通过遍历AVL树的相关部分，并结合价格或模式匹配条件进行筛选。