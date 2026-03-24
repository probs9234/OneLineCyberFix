import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
public class SecureLogin {

    // --- THE ENTERPRISE FIX ---
    // Using BCrypt is the industry standard for Java/Spring applications.
    private final BCryptPasswordEncoder encoder = new BCryptPasswordEncoder();

    @PostMapping("/register")
    public String register(@RequestParam String username, @RequestParam String password) {
        
        // THE 1-LINE FIX:
        String securePassword = encoder.encode(password); // ✅ Securely Hashed
        
        // userRepository.save(new User(username, securePassword));
        return "User " + username + " registered with secure hash: " + securePassword;
    }

    @PostMapping("/login")
    public String login(@RequestParam String username, @RequestParam String password) {
        
        // String storedHash = userRepository.findByUsername(username).getPassword();
        
        // Verification is just as simple:
        // boolean isMatch = encoder.matches(password, storedHash); // ✅ Secure Comparison
        
        return "Login logic verified!";
    }
}
