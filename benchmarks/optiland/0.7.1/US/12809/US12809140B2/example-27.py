"""US12809140B2/example-27: zoom lens, 19 elements, 50.36 to 132.81 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, d5, d12, d17, d20
    1: (50.36, 2.88, 3.7765, 13.7755, 2.9898, 33.1777),
    2: (90.11, 2.89, 25.0337, 8.9008, 7.1064, 12.6786),
    3: (132.81, 2.88, 34.4681, 2.9734, 13.2942, 2.9838),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, 5.2309398e-20, -6.5524292e-06, 1.1429545e-06, -3.6981863e-07, 8.5997734e-09, 1.6103795e-08, -2.4172466e-09, -1.8874421e-10, 6.3957304e-11, -5.0196061e-13, -8.573489e-13, 3.8659696e-14, 6.2419537e-15, -4.2080185e-16, -2.3292973e-17, 1.9543814e-18, 3.4820912e-20, -3.4528049e-21),
    23: (0.0, 4.1847518e-20, 1.5202701e-05, -1.4658192e-06, 6.8844029e-07, -1.3267968e-07, -3.7502152e-09, 3.9922706e-09, -1.2340559e-10, -7.5076932e-11, 4.2829971e-12, 8.6099146e-13, -6.1056835e-14, -5.8102561e-15, 4.5682731e-16, 2.1134016e-17, -1.7536797e-18, -3.1872937e-20, 2.6968344e-21),
    32: (0.0, 7.4925968e-20, 2.0326259e-05, 8.7122513e-05, -1.5438894e-05, -3.4495087e-06, 1.0312655e-06, 4.4322349e-08, -3.2216903e-08, 7.2323939e-10, 5.4028478e-10, -3.0845544e-11, -4.9092818e-12, 4.0430108e-13, 2.1374518e-14, -2.4189611e-15, -2.0519699e-17, 5.5957573e-18, -8.6920984e-20),
    33: (0.0, 4.2642311e-19, 5.256641e-05, 8.1363611e-05, -1.5057849e-05, -2.2601528e-06, 5.9156108e-07, 6.1899494e-08, -1.6300976e-08, -1.3988608e-09, 3.2395096e-10, 2.078465e-11, -4.3106434e-12, -1.8236747e-13, 3.5310265e-14, 8.5352677e-16, -1.5858571e-16, -1.6419976e-18, 2.960974e-19),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (77.2738, 1.9458, (1.804, 46.53)),  # 1
        (54.8064, 8.7251, (1.437, 95.1)),
        (-562.9847, 0.2615, None),
        (59.1531, 5.2634, (1.437, 95.1)),
        (197.3726, d5, None),  # 5
        (-285.6209, 2.0336, (1.437, 95.1)),
        (-112.5625, 1.6911, None),
        (1131.1026, 1.0123, (1.59282, 68.62)),
        (18.0118, 2.8648, (1.91082, 35.25)),
        (25.6469, 4.1111, None),  # 10
        (-60.4306, 0.7505, (1.816, 46.62)),
        (70.4017, d12, None),
        (50.2001, 2.8659, (2.1042, 17.02)),
        (841.8617, 0.1, None),
        (63.1047, 0.9599, (2.1042, 17.02)),  # 15
        (24.7626, 7.3318, (1.497, 81.61)),
        (-46.0413, d17, None),
        (-37.6813, 0.888, (1.497, 81.61)),
        (34.5621, 2.4229, (2.00069, 25.46)),
        (76.8432, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (21.1264, 4.9803, (1.61881, 63.85)),
        (-348.5708, 0.0998, None),
        (46.211, 0.8238, (1.90366, 31.34)),
        (14.5529, 7.5274, (1.59282, 68.62)),  # 25
        (-55.9869, 1.9998, None),
        (1356.7929, 2.492, (2.00272, 19.32)),
        (-36.3779, 0.6983, (1.834, 37.16)),
        (21.3876, 14.1206, None),
        (30.0284, 3.8563, (1.65412, 39.68)),  # 30
        (-71.7521, 1.4998, None),
        (65.6822, 1.0634, (1.80139, 45.45)),
        (19.6735, 25.3028, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.0112, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-27")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
print(json.dumps(out))
