"""US11796777B2/table-13: zoom lens, 17 elements, 6.758 to 156.05 mm, f/1.65 to 4.99. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d14, d20, d23, d25, d28
    1: (6.7582, 1.6473, 1.1251, 37.5334, 0.9935, 15.3179, 0.273, 7.4612),
    2: (78.8393, 4.376, 32.1702, 6.4883, 14.4336, 5.7809, 0.1151, 3.7161),
    3: (156.0496, 4.99, 37.3585, 1.3, 10.3298, 12.3186, 0.0972, 1.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-7.28949, 2.37103e-05, -1.39353e-06, -2.85038e-09, 2.78197e-10, -1.97442e-12),
    14: (-10.0, 7.33019e-05, -1.71815e-06, 4.43017e-09, 1.75819e-10, -1.37632e-12),
    16: (-0.30115, -1.181e-05, -1.85179e-07, 3.67923e-09, -4.01292e-11, 0.0),
    17: (3.56817, 4.04548e-05, -1.39892e-07, 3.48468e-09, -3.7976e-11, 0.0),
    24: (-2.34821, 9.18004e-06, 1.2099e-07, -5.27601e-09, 1.49508e-10, -1.81625e-12),
    25: (-2.41344, 4.89928e-05, 5.61677e-08, -9.42465e-09, 2.18601e-10, -2.2829e-12),
}  # fmt: skip


def rows(d7, d14, d20, d23, d25, d28):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (134.1572, 1.1, (1.84666, 23.78)),  # 1
        (62.6441, 6.3, (1.497, 81.61)),
        (-592.3774, 0.15, None),
        (55.4996, 5.05, (1.497, 81.61)),
        (864.2954, 0.15, None),  # 5
        (44.6647, 3.2, (1.6968, 55.46)),
        (83.4755, d7, None),
        (75.7835, 0.7, (1.91082, 35.25)),
        (13.3815, 4.0392, None),
        (-29.4609, 0.7, (1.90043, 37.37)),  # 10
        (19.5676, 3.3, (1.98612, 16.48)),
        (-57.7646, 0.7546, None),
        (-24.4633, 0.8, (1.8537, 40.6)),
        (-346.1876, d14, None),
        (INF, 0.6, None),  # 15: stop
        (25.9093, 3.8, (1.59201, 67.02)),
        (-46.8441, 0.15, None),
        (21.6811, 0.6, (1.92286, 18.9)),
        (15.4025, 6.0, (1.437, 95.1)),
        (-21.6361, d20, None),  # 20
        (-50.2621, 1.7, (1.95906, 17.47)),
        (-24.8423, 0.6, (1.6968, 55.46)),
        (15.8576, d23, None),
        (21.5323, 4.0, (1.59201, 67.02)),
        (-23.4435, d25, None),  # 25
        (1641.7241, 0.6, (1.83481, 42.72)),
        (12.3201, 5.95, (1.55032, 75.5)),
        (-17.4104, d28, None),
        (-32.1928, 0.6, (2.00069, 25.46)),
        (-30000.0, 2.0, None),  # 30
        (INF, 2.4, (1.5168, 64.2)),
        (INF, 1.6255, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11796777B2/table-13")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
