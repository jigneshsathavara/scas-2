
def calculate_normalized_gain(pre_pct, post_pct):
    try:
        pre = float(pre_pct)
        post = float(post_pct)
    except (ValueError, TypeError):
        return 0.0, "N/A"
        
    abs_gain = round(post - pre, 2)
    
    if pre >= 100.0:
        g = 1.0 if post >= 100.0 else 0.0
    elif post < pre:
        denom = 100.0 - pre
        g = round((post - pre) / denom, 3) if denom > 0 else -1.0
    else:
        denom = 100.0 - pre
        g = round((post - pre) / denom, 3) if denom > 0 else 0.0
        
    if g >= 0.70:
        interpretation = "High Gain (Exceptional)"
        badge_class = "success"
    elif g >= 0.30:
        interpretation = "Medium Gain (Satisfactory)"
        badge_class = "indigo"
    elif g >= 0.0:
        interpretation = "Low Gain (Needs Attention)"
        badge_class = "warning"
    else:
        interpretation = "Negative Gain (Remedial Alert)"
        badge_class = "danger"
        
    return g, interpretation, badge_class, abs_gain

def determine_mastery_level(percentage):
    if percentage >= 85.0:
        return "Mastery (Exemplary)", "success"
    elif percentage >= 70.0:
        return "Proficient (Advanced)", "indigo"
    elif percentage >= 50.0:
        return "Developing (Competent)", "warning"
    else:
        return "Novice (Remedial Needed)", "danger"

SUBJECT_UNITS = {
    'MCA-104': [
        {'unit_number': 1, 'title': 'Unit 1: Finite Automata & Regular Expressions', 'total_questions': 5},
        {'unit_number': 2, 'title': 'Unit 2: Context-Free Grammars & Pushdown Automata', 'total_questions': 5},
        {'unit_number': 3, 'title': 'Unit 3: Turing Machines & Computability Theory', 'total_questions': 5},
        {'unit_number': 4, 'title': 'Unit 4: Decidability & The Halting Problem', 'total_questions': 5},
        {'unit_number': 5, 'title': 'Unit 5: Computational Complexity (P vs NP)', 'total_questions': 5},
    ],
    'MCA-105': [
        {'unit_number': 1, 'title': 'Unit 1: Lexical Analysis & Tokenization', 'total_questions': 5},
        {'unit_number': 2, 'title': 'Unit 2: Syntax Analysis & LR/LL Parsing', 'total_questions': 5},
        {'unit_number': 3, 'title': 'Unit 3: Semantic Analysis & Type Systems', 'total_questions': 5},
        {'unit_number': 4, 'title': 'Unit 4: Intermediate Code Generation (TAC)', 'total_questions': 5},
        {'unit_number': 5, 'title': 'Unit 5: Code Optimization & Register Allocation', 'total_questions': 5},
    ]
}

DEFAULT_UNITS = [
    {'unit_number': 1, 'title': 'Unit 1: Fundamentals & Prerequisite Foundations', 'total_questions': 5},
    {'unit_number': 2, 'title': 'Unit 2: Core Concepts & Principles', 'total_questions': 5},
    {'unit_number': 3, 'title': 'Unit 3: Architectural Design & Modeling', 'total_questions': 5},
    {'unit_number': 4, 'title': 'Unit 4: Advanced Implementation & Techniques', 'total_questions': 5},
    {'unit_number': 5, 'title': 'Unit 5: Evaluation, Optimization & Applications', 'total_questions': 5},
]

def get_units_for_subject(subject_code):
    return SUBJECT_UNITS.get(subject_code, DEFAULT_UNITS)

QUESTION_BANK = {
    'MCA-104': {
        1: {
            'pre-test': [
                {
                    'id': 1,
                    'question': 'Which of the following formal models has the strictly lowest computing power?',
                    'options': ['A) Deterministic Finite Automaton (DFA)', 'B) Pushdown Automaton (PDA)', 'C) Turing Machine (TM)', 'D) Linear Bounded Automaton (LBA)'],
                    'answer': 'A',
                    'explanation': 'DFA recognizes regular languages and has no auxiliary storage memory (finite states only).'
                },
                {
                    'id': 2,
                    'question': 'What is the language recognized by the regular expression (0+1)* ?',
                    'options': ['A) All binary strings containing equal 0s and 1s', 'B) Set of all binary strings of any length including empty string', 'C) Binary strings starting with 0', 'D) Binary strings of even length'],
                    'answer': 'B',
                    'explanation': '(0+1)* generates the Kleene closure over the binary alphabet {0, 1}.'
                },
                {
                    'id': 3,
                    'question': 'How many states are in the minimal DFA accepting strings over {a, b} that end in "ab"?',
                    'options': ['A) 2 states', 'B) 3 states', 'C) 4 states', 'D) 5 states'],
                    'answer': 'B',
                    'explanation': 'States correspond to suffixes: empty/other, ends in "a", ends in "ab" (accepting).'
                },
                {
                    'id': 4,
                    'question': 'Can every Non-Deterministic Finite Automaton (NFA) be converted into an equivalent DFA?',
                    'options': ['A) Yes, always via powerset construction', 'B) Only if the NFA has no epsilon transitions', 'C) No, NFAs are strictly more expressive', 'D) Only for finite alphabets with 1 symbol'],
                    'answer': 'A',
                    'explanation': 'Subset / powerset construction proves DFAs and NFAs recognize the exact same class of regular languages.'
                },
                {
                    'id': 5,
                    'question': 'Which property is NOT closed under regular languages?',
                    'options': ['A) Union', 'B) Intersection', 'C) Infinite Union', 'D) Complement'],
                    'answer': 'C',
                    'explanation': 'Regular languages are closed under finite union, but NOT arbitrary infinite union.'
                }
            ],
            'post-test': [
                {
                    'id': 1,
                    'question': 'According to the Myhill-Nerode Theorem, a language L is regular if and only if:',
                    'options': ['A) It can be generated by an ambiguous grammar', 'B) Its equivalence relation IL has a finite index', 'C) It can simulate a stack automaton', 'D) Its pumping length is greater than 10'],
                    'answer': 'B',
                    'explanation': 'Myhill-Nerode states L is regular iff the number of equivalence classes of IL is finite.'
                },
                {
                    'id': 2,
                    'question': 'In the Pumping Lemma for regular languages, if s in L with |s| >= p, which condition must hold for s = xyz?',
                    'options': ['A) |y| > 0 and |xy| <= p and for all i >= 0, xy^i z in L', 'B) |x| > 0 and |yz| <= p', 'C) |xyz| <= p', 'D) y must contain equal numbers of 0s and 1s'],
                    'answer': 'A',
                    'explanation': 'Standard pumping lemma condition: |y| > 0, |xy| <= p, and pumping y any non-negative times preserves membership.'
                },
                {
                    'id': 3,
                    'question': 'What is the maximum number of states in a minimal DFA equivalent to an NFA with n states?',
                    'options': ['A) n^2', 'B) 2^n', 'C) 2n', 'D) n!'],
                    'answer': 'B',
                    'explanation': 'The powerset construction generates states from P(Q), which contains 2^n subsets.'
                },
                {
                    'id': 4,
                    'question': 'Which algorithm effectively minimizes a given DFA in O(k n log n) time complexity?',
                    'options': ['A) Dijkstra Algorithm', 'B) Hopcroft Algorithm', 'C) Prim Algorithm', 'D) Knuth-Morris-Pratt Algorithm'],
                    'answer': 'B',
                    'explanation': "Hopcroft's DFA minimization partition algorithm runs in O(k n log n)."
                },
                {
                    'id': 5,
                    'question': 'Which of the following languages is provably NOT regular using the Pumping Lemma?',
                    'options': ['A) { w in {0,1}* | w contains 010 }', 'B) { 0^n 1^n | n >= 0 }', 'C) { w in {0,1}* | length of w is a multiple of 3 }', 'D) { 0^n 1^m | n, m >= 0 }'],
                    'answer': 'B',
                    'explanation': '{ 0^n 1^n | n >= 0 } requires counting matching zeroes and ones, requiring memory beyond a finite state machine.'
                }
            ]
        },
        2: {
            'pre-test': [
                {
                    'id': 1,
                    'question': 'What type of memory does a Pushdown Automaton (PDA) utilize?',
                    'options': ['A) Random Access Memory (RAM)', 'B) First-In-Last-Out Stack', 'C) Queue (FIFO)', 'D) Two-way Infinite Tape'],
                    'answer': 'B',
                    'explanation': 'A PDA augments a finite control unit with a single unbounded LIFO stack.'
                },
                {
                    'id': 2,
                    'question': 'Context-Free Grammars generate which level in the Chomsky Hierarchy?',
                    'options': ['A) Type 0', 'B) Type 1', 'C) Type 2', 'D) Type 3'],
                    'answer': 'C',
                    'explanation': 'Type 0: Unrestricted, Type 1: Context-Sensitive, Type 2: Context-Free, Type 3: Regular.'
                },
                {
                    'id': 3,
                    'question': 'Which production rule form characterizes Chomsky Normal Form (CNF)?',
                    'options': ['A) A -> BC or A -> a', 'B) A -> aB or A -> a', 'C) A -> alpha B beta', 'D) A -> epsilon only'],
                    'answer': 'A',
                    'explanation': 'In CNF, every production is either of the form A -> BC (two non-terminals) or A -> a (single terminal).'
                },
                {
                    'id': 4,
                    'question': 'Can a deterministic PDA (DPDA) recognize every language recognized by a non-deterministic PDA (NPDA)?',
                    'options': ['A) Yes, they are equivalent', 'B) No, NPDAs are strictly more powerful than DPDAs', 'C) DPDAs are more powerful', 'D) Only for finite languages'],
                    'answer': 'B',
                    'explanation': 'Unlike finite automata, NPDAs recognize all CFLs while DPDAs recognize only deterministic CFLs (e.g. {ww^R} requires non-determinism).'
                },
                {
                    'id': 5,
                    'question': 'Which algorithm decides if a string w is in L(G) for a CFG G in CNF in O(n^3) time?',
                    'options': ['A) CYK Algorithm', 'B) Dijkstra Algorithm', 'C) Floyd-Warshall', 'D) A* Search'],
                    'answer': 'A',
                    'explanation': 'Cocke-Younger-Kasami (CYK) dynamic programming algorithm solves CFG parsing in O(n^3 |G|).'
                }
            ],
            'post-test': [
                {
                    'id': 1,
                    'question': 'Is the language { a^n b^n c^n | n >= 1 } context-free?',
                    'options': ['A) Yes, recognized by a PDA', 'B) No, proved via the CFL Pumping Lemma', 'C) Yes, it is a deterministic CFL', 'D) Yes, generated by an S-grammar'],
                    'answer': 'B',
                    'explanation': 'Using uvxyz pumping lemma for CFLs, one stack cannot simultaneously coordinate counts across three disjoint symbols.'
                },
                {
                    'id': 2,
                    'question': 'What is the closure property of Context-Free Languages under intersection?',
                    'options': ['A) Closed under arbitrary intersection', 'B) NOT closed under intersection, but closed under intersection with a regular language', 'C) Closed under complementation', 'D) Neither union nor intersection closed'],
                    'answer': 'B',
                    'explanation': 'CFLs are not closed under intersection (e.g. {a^n b^n c^m} intersect {a^m b^n c^n} = {a^n b^n c^n}), but CFL intersect Regular is CFL.'
                },
                {
                    'id': 3,
                    'question': 'A grammar G is ambiguous if:',
                    'options': ['A) It contains left-recursion', 'B) There exists some string w with two or more distinct leftmost derivations', 'C) It has unreachable symbols', 'D) It cannot be converted to GNF'],
                    'answer': 'B',
                    'explanation': 'Ambiguity implies multiple distinct parse trees or leftmost derivations for at least one string in L(G).'
                },
                {
                    'id': 4,
                    'question': 'In Greibach Normal Form (GNF), every production has which format?',
                    'options': ['A) A -> a alpha (where a is terminal, alpha is string of non-terminals)', 'B) A -> BC', 'C) A -> alpha a beta', 'D) A -> a | b | c'],
                    'answer': 'A',
                    'explanation': 'GNF productions begin with exactly one terminal followed by zero or more non-terminals.'
                },
                {
                    'id': 5,
                    'question': 'Is checking whether a Context-Free Grammar is ambiguous decidable?',
                    'options': ['A) Decidable in polynomial time', 'B) Decidable in exponential time', 'C) Undecidable', 'D) Decidable only for CNF grammars'],
                    'answer': 'C',
                    'explanation': 'The ambiguity problem for general CFGs is undecidable (reducible from Post Correspondence Problem).'
                }
            ]
        }
    },
    'MCA-105': {
        1: {
            'pre-test': [
                {
                    'id': 1,
                    'question': 'What is the primary role of the Lexical Analyzer (Scanner) in a compiler?',
                    'options': ['A) Generating machine instructions', 'B) Converting raw source code characters into meaningful tokens', 'C) Constructing the abstract syntax tree', 'D) Optimizing memory layout'],
                    'answer': 'B',
                    'explanation': 'Lexical analysis scans the source character stream and groups them into lexical tokens (keywords, identifiers, literals).'
                },
                {
                    'id': 2,
                    'question': 'Which tool is most commonly used to generate lexical analyzers automatically?',
                    'options': ['A) Yacc / Bison', 'B) Lex / Flex', 'C) LLVM', 'D) GDB'],
                    'answer': 'B',
                    'explanation': 'Lex/Flex takes regular expression patterns and outputs a C/C++ deterministic scanner.'
                },
                {
                    'id': 3,
                    'question': 'What is a lexeme?',
                    'options': ['A) An abstract grammar token category', 'B) The concrete instance of characters matching a token pattern in source text', 'C) A syntax error flag', 'D) A machine register symbol'],
                    'answer': 'B',
                    'explanation': 'A lexeme is the actual character sequence in the source code matching a token pattern (e.g. "count", "3.1415").'
                },
                {
                    'id': 4,
                    'question': 'Which data structure is maintained by compilers to track identifiers, types, and scope?',
                    'options': ['A) Symbol Table', 'B) Parse Tree', 'C) Flow Graph', 'D) Call Stack'],
                    'answer': 'A',
                    'explanation': 'The symbol table stores names, scope, data types, and memory offsets across compiler phases.'
                },
                {
                    'id': 5,
                    'question': 'What buffering scheme handles lookahead efficiently without testing every buffer boundary?',
                    'options': ['A) Single circular buffer', 'B) Dual buffer with sentinels (EOF markers)', 'C) Dynamic linked list buffer', 'D) Cache line hashing'],
                    'answer': 'B',
                    'explanation': 'Two-buffer scheme using sentinels eliminates boundary testing on each individual character.'
                }
            ],
            'post-test': [
                {
                    'id': 1,
                    'question': 'How does Lex resolve conflict when two patterns match the exact same input prefix?',
                    'options': ['A) Random choice', 'B) First rule specified in the lex specification file', 'C) Longest match rule only', 'D) Throws compile-time ambiguity error'],
                    'answer': 'B',
                    'explanation': 'When matching lengths are equal, Lex chooses the rule listed earliest in the specification file.'
                },
                {
                    'id': 2,
                    'question': 'What rule governs token selection when one valid token prefix is a subset of another longer match (e.g. "if" vs "iffy")?',
                    'options': ['A) Longest prefix match (Maximal Munch)', 'B) Shortest prefix match', 'C) Keyword precedence', 'D) Lookahead skip'],
                    'answer': 'A',
                    'explanation': 'Maximal munch ensures "iffy" is treated as an identifier rather than keyword "if" followed by "fy".'
                },
                {
                    'id': 3,
                    'question': 'In converting a Non-Deterministic Finite Automaton (NFA) to a DFA in a scanner generator, which operation calculates reachable states via epsilon moves?',
                    'options': ['A) Epsilon-closure(s)', 'B) Transition kernel', 'C) Followpos calculation', 'D) Firstpos union'],
                    'answer': 'A',
                    'explanation': 'Epsilon-closure computes all states reachable from a given state without consuming any input character.'
                },
                {
                    'id': 4,
                    'question': 'In Direct DFA construction from regular expressions, followpos(i) defines:',
                    'options': ['A) The set of positions that can immediately follow position i in an accepted string', 'B) The root operator of the syntax tree', 'C) The lookahead depth of the scanner', 'D) The number of states to prune'],
                    'answer': 'A',
                    'explanation': 'followpos(i) provides direct state transitions in McNaughton-Yamada-Thompson direct DFA synthesis.'
                },
                {
                    'id': 5,
                    'question': 'Which phase of compiler directly consumes tokens produced by the lexical analyzer?',
                    'options': ['A) Code Generator', 'B) Syntax Analyzer (Parser)', 'C) Target Optimizer', 'D) Linker / Loader'],
                    'answer': 'B',
                    'explanation': 'The Parser repeatedly invokes get_next_token() to build parse trees or abstract syntax trees (AST).'
                }
            ]
        }
    }
}

def get_questions_for_test(subject_code, unit_number, test_type):
    subj_data = QUESTION_BANK.get(subject_code)
    if subj_data and unit_number in subj_data:
        test_data = subj_data[unit_number].get(test_type)
        if test_data:
            return test_data
            
    unit_label = f"Unit {unit_number}"
    if test_type == 'pre-test':
        return [
            {
                'id': 1,
                'question': f'[{unit_label} Prerequisite] What is the core fundamental principle underlying this module?',
                'options': ['A) Structured algorithmic decomposition', 'B) Random execution without invariants', 'C) Unconstrained memory access', 'D) Non-deterministic side effects'],
                'answer': 'A',
                'explanation': 'Foundational computer science modules rely on systematic decomposition and formal invariants.'
            },
            {
                'id': 2,
                'question': f'[{unit_label} Baseline] Which asymptotic notation represents the tight mathematical bound of an algorithm?',
                'options': ['A) Big-O', 'B) Big-Theta', 'C) Big-Omega', 'D) Little-o'],
                'answer': 'B',
                'explanation': 'Theta notation describes both the upper and lower bounds simultaneously.'
            },
            {
                'id': 3,
                'question': f'[{unit_label} Knowledge] Which data structure provides O(1) average-case key lookup time?',
                'options': ['A) Binary Search Tree', 'B) Hash Table', 'C) Linked List', 'D) Sorted Array'],
                'answer': 'B',
                'explanation': 'Hash tables compute bucket indexes directly from keys in O(1) amortized time.'
            },
            {
                'id': 4,
                'question': f'[{unit_label} Modeling] State-space representations in this unit require which essential component?',
                'options': ['A) Initial state, transition relations, and termination condition', 'B) Hardware-specific microcode', 'C) Infinite recursion', 'D) Floating point unit'],
                'answer': 'A',
                'explanation': 'Formal state machine models must declare initial states, transition functions, and terminal/goal states.'
            },
            {
                'id': 5,
                'question': f'[{unit_label} Readiness] What is the primary purpose of conducting a formative Pre-Test?',
                'options': ['A) Final grading', 'B) Establish baseline diagnostic knowledge and prerequisite readiness', 'C) University ranking', 'D) Placement evaluation'],
                'answer': 'B',
                'explanation': 'Pre-tests identify existing cognitive gaps to tailor instruction before new topics begin.'
            }
        ]
    else:
        return [
            {
                'id': 1,
                'question': f'[{unit_label} Advanced Mastery] Which design tradeoff is optimized in this unit implementation?',
                'options': ['A) Time complexity vs Space complexity balance', 'B) Ignoring runtime constraints', 'C) Linear search over indexed search', 'D) Redundant computation'],
                'answer': 'A',
                'explanation': 'Advanced software engineering balances execution latency against memory utilization.'
            },
            {
                'id': 2,
                'question': f'[{unit_label} Synthesis] Under high-load concurrency, how is state consistency guaranteed in this module?',
                'options': ['A) ACID transactional isolation & atomic commit protocols', 'B) Unsynchronized shared memory', 'C) Disabling error logging', 'D) Suppressing exceptions'],
                'answer': 'A',
                'explanation': 'ACID guarantees (Atomicity, Consistency, Isolation, Durability) ensure reliable state preservation.'
            },
            {
                'id': 3,
                'question': f'[{unit_label} Outcome] How is the pedagogical effectiveness of this unit quantitatively evaluated?',
                'options': ['A) Hake normalized learning gain: g = (Post - Pre)/(100 - Pre)', 'B) Subjective attendance rating', 'C) Course fee payment date', 'D) Total lecture hours logged'],
                'answer': 'A',
                'explanation': "Hake's normalized gain measures how much of possible learning was achieved by students."
            },
            {
                'id': 4,
                'question': f'[{unit_label} Optimization] Which technique eliminates redundant evaluations in intermediate code representations?',
                'options': ['A) Common Subexpression Elimination', 'B) Infinite looping', 'C) Dead code generation', 'D) Memory fragmentation'],
                'answer': 'A',
                'explanation': 'Common subexpression elimination identifies identical computations and reuses the cached result.'
            },
            {
                'id': 5,
                'question': f'[{unit_label} Critical Evaluation] What action is indicated when a student cohort achieves g < 0.30?',
                'options': ['A) Initiate targeted remedial bridge tutorials & concept reinforcement', 'B) Proceed immediately to final exams', 'C) Discard unit topics', 'D) Penalize students'],
                'answer': 'A',
                'explanation': 'Low normalized gain alerts faculty to conduct remedial sessions and review instructional delivery.'
            }
        ]

