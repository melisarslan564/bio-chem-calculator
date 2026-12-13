import re

atomic_masses = {
    'H': 1.008, 'He': 4.003, 'Li': 6.941, 'Be': 9.012, 'B': 10.811,
    'C': 12.011, 'N': 14.007, 'O': 15.999, 'F': 18.998, 'Ne': 20.180,
    'Na': 22.990, 'Mg': 24.305, 'Al': 26.982, 'Si': 28.086, 'P': 30.974,
    'S': 32.065, 'Cl': 35.453, 'K': 39.098, 'Ca': 40.078, 'Fe': 55.845
}

def parse_formula(formula):
    pattern = r'(A-Z)(\d)'
    elements = {}
    for element, count in re.findall(pattern, formula):
        if not element:
            continue
        count = int(count) if count else 1
        elements[element] = elements.get(element, 0) + count
    return elements

def calculate_molar_mass(elements):
    total_mass = 0
    total_atoms = 0
    for element, count in elements.items():
        mass = atomic_masses.get(element, 0)
        total_mass += mass * count
        total_atoms += count
    return total_mass, total_atoms

if _name_ == '_main_':
    formula = input('Kimyasal formul girin (orn: C6H12O6): ')
    parsed = parse_formula(formula)
    molar_mass, total_atoms = calculate_molar_mass(parsed)
    print(f'Formul: {formula}')
    print(f'Mol Kutlesi: {molar_mass:.3f} g/mol')
    print(f'Toplam Atom Sayisi: {total_atoms}')
    print('Atom Dagilimi:', parsed)
