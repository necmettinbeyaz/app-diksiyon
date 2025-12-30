import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'dart:convert';

void main() {
  runApp(const DiksioyonProApp());
}

class DiksioyonProApp extends StatelessWidget {
  const DiksioyonProApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: '🎤 Diksiyon Pro',
      theme: ThemeData(
        primaryColor: const Color(0xFF667eea),
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF667eea),
          brightness: Brightness.light,
        ),
      ),
      home: const AuthScreen(),
    );
  }
}

// ============================================
// GİRİŞ EKRANI
// ============================================
class AuthScreen extends StatefulWidget {
  const AuthScreen({Key? key}) : super(key: key);

  @override
  State<AuthScreen> createState() => _AuthScreenState();
}

class _AuthScreenState extends State<AuthScreen> with SingleTickerProviderStateMixin {
  late TabController _tabController;
  final TextEditingController _loginEmailController = TextEditingController();
  final TextEditingController _loginPasswordController = TextEditingController();
  final TextEditingController _regNameController = TextEditingController();
  final TextEditingController _regEmailController = TextEditingController();
  final TextEditingController _regPasswordController = TextEditingController();

  List<Map<String, dynamic>> users = [
    {
      'id': 1,
      'name': 'Demo Kullanıcı',
      'email': 'test@test.com',
      'password': base64.encode(utf8.encode('123456')),
    }
  ];

  @override
  void initState() {
    super.initState();
    _tabController = TabController(length: 2, vsync: this);
  }

  void _login() {
    final email = _loginEmailController.text;
    final password = _loginPasswordController.text;

    final user = users.firstWhere(
      (u) => u['email'] == email && u['password'] == base64.encode(utf8.encode(password)),
      orElse: () => {},
    );

    if (user.isNotEmpty) {
      Navigator.of(context).pushReplacement(
        MaterialPageRoute(builder: (_) => HomeScreen(user: user)),
      );
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('❌ Hatalı bilgiler!')),
      );
    }
  }

  void _register() {
    final name = _regNameController.text;
    final email = _regEmailController.text;
    final password = _regPasswordController.text;

    if (name.isEmpty || email.isEmpty || password.isEmpty || password.length < 6) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('❌ Geçersiz bilgiler!')),
      );
      return;
    }

    if (users.any((u) => u['email'] == email)) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('❌ E-posta zaten kayıtlı!')),
      );
      return;
    }

    users.add({
      'id': users.length + 1,
      'name': name,
      'email': email,
      'password': base64.encode(utf8.encode(password)),
    });

    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text('✅ Üyelik başarılı! Giriş yapın.')),
    );

    _tabController.animateTo(0);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: [Color(0xFF1f2937), Color(0xFF111827)],
          ),
        ),
        child: SafeArea(
          child: Column(
            children: [
              Padding(
                padding: const EdgeInsets.all(20),
                child: Text(
                  '🎤 Diksiyon Pro',
                  style: Theme.of(context).textTheme.headlineLarge?.copyWith(
                    color: Colors.white,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ),
              Expanded(
                child: TabBarView(
                  controller: _tabController,
                  children: [
                    // GİRİŞ TAB
                    _buildLoginTab(),
                    // KAYIT TAB
                    _buildRegisterTab(),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
      bottomNavigationBar: TabBar(
        controller: _tabController,
        labelColor: Colors.white,
        unselectedLabelColor: Colors.grey,
        indicator: const BoxDecoration(
          border: Border(top: BorderSide(color: Colors.white, width: 3)),
        ),
        tabs: const [
          Tab(text: '🔐 Giriş Yap'),
          Tab(text: '📝 Üye Ol'),
        ],
      ),
    );
  }

  Widget _buildLoginTab() {
    return SingleChildScrollView(
      padding: const EdgeInsets.all(20),
      child: Column(
        children: [
          Card(
            color: Colors.blue.shade100,
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Row(
                children: [
                  const Icon(Icons.info, color: Colors.blue),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(
                      'Demo: test@test.com / 123456',
                      style: Theme.of(context).textTheme.bodySmall,
                    ),
                  ),
                ],
              ),
            ),
          ),
          const SizedBox(height: 20),
          TextField(
            controller: _loginEmailController,
            decoration: InputDecoration(
              labelText: '📧 E-posta',
              border: OutlineInputBorder(borderRadius: BorderRadius.circular(10)),
              filled: true,
              fillColor: Colors.white,
            ),
          ),
          const SizedBox(height: 15),
          TextField(
            controller: _loginPasswordController,
            obscureText: true,
            decoration: InputDecoration(
              labelText: '🔐 Şifre',
              border: OutlineInputBorder(borderRadius: BorderRadius.circular(10)),
              filled: true,
              fillColor: Colors.white,
            ),
          ),
          const SizedBox(height: 20),
          ElevatedButton(
            onPressed: _login,
            style: ElevatedButton.styleFrom(
              minimumSize: const Size.fromHeight(50),
              backgroundColor: const Color(0xFF667eea),
            ),
            child: const Text('Giriş Yap', style: TextStyle(color: Colors.white)),
          ),
        ],
      ),
    );
  }

  Widget _buildRegisterTab() {
    return SingleChildScrollView(
      padding: const EdgeInsets.all(20),
      child: Column(
        children: [
          TextField(
            controller: _regNameController,
            decoration: InputDecoration(
              labelText: '👤 Ad-Soyad',
              border: OutlineInputBorder(borderRadius: BorderRadius.circular(10)),
              filled: true,
              fillColor: Colors.white,
            ),
          ),
          const SizedBox(height: 15),
          TextField(
            controller: _regEmailController,
            decoration: InputDecoration(
              labelText: '📧 E-posta',
              border: OutlineInputBorder(borderRadius: BorderRadius.circular(10)),
              filled: true,
              fillColor: Colors.white,
            ),
          ),
          const SizedBox(height: 15),
          TextField(
            controller: _regPasswordController,
            obscureText: true,
            decoration: InputDecoration(
              labelText: '🔐 Şifre',
              border: OutlineInputBorder(borderRadius: BorderRadius.circular(10)),
              filled: true,
              fillColor: Colors.white,
            ),
          ),
          const SizedBox(height: 20),
          ElevatedButton(
            onPressed: _register,
            style: ElevatedButton.styleFrom(
              minimumSize: const Size.fromHeight(50),
              backgroundColor: Colors.green,
            ),
            child: const Text('Üye Ol', style: TextStyle(color: Colors.white)),
          ),
        ],
      ),
    );
  }

  @override
  void dispose() {
    _tabController.dispose();
    _loginEmailController.dispose();
    _loginPasswordController.dispose();
    _regNameController.dispose();
    _regEmailController.dispose();
    _regPasswordController.dispose();
    super.dispose();
  }
}

// ============================================
// ANA EKRAN
// ============================================
class HomeScreen extends StatefulWidget {
  final Map<String, dynamic> user;

  const HomeScreen({Key? key, required this.user}) : super(key: key);

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int _selectedIndex = 0;
  List<Map<String, dynamic>> words = [];
  int gameScore = 0;
  int gameIndex = 0;
  String? gameMode;

  void _addWord(String word, String pronunciation, String meaning) {
    setState(() {
      words.add({
        'id': words.length + 1,
        'word': word,
        'pronunciation': pronunciation,
        'meaning': meaning,
        'status': 'learning',
        'dateAdded': DateTime.now().toString(),
      });
    });
  }

  void _startGame(String mode) {
    setState(() {
      gameMode = mode;
      gameIndex = 0;
      gameScore = 0;
    });
  }

  void _nextQuestion() {
    setState(() {
      gameIndex++;
      if (gameIndex >= words.length) {
        gameMode = null;
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('🎤 Diksiyon Pro'),
        elevation: 0,
        actions: [
          Padding(
            padding: const EdgeInsets.all(16),
            child: Center(
              child: Text('👋 ${widget.user['name']}', style: const TextStyle(color: Colors.white)),
            ),
          ),
        ],
      ),
      body: _buildBody(),
      bottomNavigationBar: BottomNavigationBar(
        currentIndex: _selectedIndex,
        onTap: (index) => setState(() => _selectedIndex = index),
        items: const [
          BottomNavigationBarItem(icon: Icon(Icons.home), label: 'Dashboard'),
          BottomNavigationBarItem(icon: Icon(Icons.fitness_center), label: 'Egzersizler'),
          BottomNavigationBarItem(icon: Icon(Icons.book), label: 'Kelimeler'),
          BottomNavigationBarItem(icon: Icon(Icons.gamepad), label: 'Oyunlar'),
        ],
      ),
    );
  }

  Widget _buildBody() {
    switch (_selectedIndex) {
      case 0:
        return _buildDashboard();
      case 1:
        return _buildExercises();
      case 2:
        return _buildWords();
      case 3:
        return _buildGames();
      default:
        return Container();
    }
  }

  Widget _buildDashboard() {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        const SizedBox(height: 20),
        Text(
          '🎉 Hoş Geldin!',
          style: Theme.of(context).textTheme.headlineMedium,
        ),
        const SizedBox(height: 20),
        GridView.count(
          crossAxisCount: 2,
          shrinkWrap: true,
          physics: const NeverScrollableScrollPhysics(),
          mainAxisSpacing: 16,
          crossAxisSpacing: 16,
          children: [
            _buildStatCard('📅 Bugün', '0'),
            _buildStatCard('⏰ Hafta', '0'),
            _buildStatCard('📖 Kelime', words.length.toString()),
            _buildStatCard('🏆 Toplam', '0'),
          ],
        ),
      ],
    );
  }

  Widget _buildStatCard(String title, String value) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text(title, style: Theme.of(context).textTheme.bodySmall),
            const SizedBox(height: 8),
            Text(value, style: Theme.of(context).textTheme.headlineSmall),
          ],
        ),
      ),
    );
  }

  Widget _buildExercises() {
    final exercises = [
      {'name': '🫁 Diyafram Nefesi', 'duration': '5 dk', 'desc': 'Nefes kontrol'},
      {'name': '🔊 Güç Nefesi', 'duration': '4 dk', 'desc': 'Uzun cümleler'},
      {'name': '🎭 Tekerleme', 'duration': '5 dk', 'desc': 'Dil çevikliği'},
    ];

    return ListView(
      padding: const EdgeInsets.all(16),
      children: exercises
          .map((e) => Card(
            child: ListTile(
              title: Text(e['name']!),
              subtitle: Text(e['desc']!),
              trailing: Text(e['duration']!),
              onTap: () {
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(content: Text('${e['name']} başladı!')),
                );
              },
            ),
          ))
          .toList(),
    );
  }

  Widget _buildWords() {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        ElevatedButton.icon(
          onPressed: _showAddWordDialog,
          icon: const Icon(Icons.add),
          label: const Text('➕ Kelime Ekle'),
        ),
        const SizedBox(height: 16),
        if (words.isEmpty)
          Center(
            child: Text(
              '📚 Henüz kelime yok',
              style: Theme.of(context).textTheme.bodySmall,
            ),
          )
        else
          ...words.map((word) => Card(
            child: ListTile(
              title: Text(word['word']),
              subtitle: Text(word['pronunciation']),
              trailing: Text(word['meaning']),
            ),
          )),
      ],
    );
  }

  Widget _buildGames() {
    if (gameMode == null) {
      return ListView(
        padding: const EdgeInsets.all(16),
        children: [
          const SizedBox(height: 20),
          if (words.isEmpty)
            Center(
              child: Text(
                '📚 Oyun oynamak için kelime ekleyin',
                style: Theme.of(context).textTheme.bodySmall,
              ),
            )
          else ...[
            _buildGameCard('⚡ Hızlı Cevap', 'Anlamını tahmin et', 'quick'),
            _buildGameCard('📝 Yazım', 'Kelimeyi yazın', 'spell'),
            _buildGameCard('🔤 Eşleştirme', 'Anlamı bulun', 'match'),
            _buildGameCard('🎪 Duygu', 'Hangi duyguyla?', 'emotion'),
          ],
        ],
      );
    } else {
      return _buildGameScreen();
    }
  }

  Widget _buildGameCard(String title, String desc, String mode) {
    return Card(
      child: ListTile(
        title: Text(title),
        subtitle: Text(desc),
        onTap: () => _startGame(mode),
        trailing: const Icon(Icons.play_arrow),
      ),
    );
  }

  Widget _buildGameScreen() {
    if (gameIndex >= words.length) {
      return Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text('🎉 Tamamlandı!', style: Theme.of(context).textTheme.headlineMedium),
            const SizedBox(height: 16),
            Text('Skor: $gameScore/${words.length}', style: Theme.of(context).textTheme.headlineSmall),
            const SizedBox(height: 32),
            ElevatedButton(
              onPressed: () => setState(() => gameMode = null),
              child: const Text('Geri Dön'),
            ),
          ],
        ),
      );
    }

    final word = words[gameIndex];

    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        LinearProgressIndicator(value: (gameIndex + 1) / words.length),
        const SizedBox(height: 20),
        Text(
          '${gameIndex + 1}/${words.length}',
          style: Theme.of(context).textTheme.titleLarge,
        ),
        const SizedBox(height: 16),
        if (gameMode == 'quick') ...[
          Text('Okunuş: ${word['pronunciation']}', style: Theme.of(context).textTheme.bodyLarge),
          const SizedBox(height: 16),
          Text('Kelime: ${word['word']}', style: Theme.of(context).textTheme.headlineSmall),
          const SizedBox(height: 32),
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceEvenly,
            children: [
              ElevatedButton.icon(
                onPressed: () {
                  setState(() => gameScore++);
                  _nextQuestion();
                },
                icon: const Icon(Icons.check),
                label: const Text('✅ Biliyorum'),
              ),
              ElevatedButton.icon(
                onPressed: _nextQuestion,
                icon: const Icon(Icons.close),
                label: const Text('❌ Bilmiyorum'),
              ),
            ],
          ),
        ] else if (gameMode == 'spell') ...[
          Text('Anlam: ${word['meaning']}', style: Theme.of(context).textTheme.bodyLarge),
          const SizedBox(height: 16),
          TextField(
            decoration: InputDecoration(
              labelText: 'Kelimeyi yazın',
              border: OutlineInputBorder(borderRadius: BorderRadius.circular(10)),
            ),
            onSubmitted: (answer) {
              if (answer.toLowerCase() == word['word'].toLowerCase()) {
                setState(() => gameScore++);
              }
              _nextQuestion();
            },
          ),
        ] else if (gameMode == 'emotion') ...[
          Text('Kelime: ${word['word']}', style: Theme.of(context).textTheme.headlineSmall),
          const SizedBox(height: 16),
          Text('Anlam: ${word['meaning']}', style: Theme.of(context).textTheme.bodySmall),
          const SizedBox(height: 32),
          Wrap(
            spacing: 8,
            children: ['😊', '😢', '😠', '😲', '😴']
                .map((emoji) => ElevatedButton(
                  onPressed: _nextQuestion,
                  child: Text(emoji, style: const TextStyle(fontSize: 24)),
                ))
                .toList(),
          ),
        ],
      ],
    );
  }

  void _showAddWordDialog() {
    final wordController = TextEditingController();
    final pronouncingController = TextEditingController();
    final meaningController = TextEditingController();

    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('➕ Kelime Ekle'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            TextField(
              controller: wordController,
              decoration: const InputDecoration(labelText: 'Kelime'),
            ),
            const SizedBox(height: 12),
            TextField(
              controller: pronouncingController,
              decoration: const InputDecoration(labelText: 'Okunuşu'),
            ),
            const SizedBox(height: 12),
            TextField(
              controller: meaningController,
              decoration: const InputDecoration(labelText: 'Anlamı'),
            ),
          ],
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('İptal'),
          ),
          ElevatedButton(
            onPressed: () {
              _addWord(
                wordController.text,
                pronouncingController.text,
                meaningController.text,
              );
              Navigator.pop(context);
            },
            child: const Text('Ekle'),
          ),
        ],
      ),
    );
  }
}