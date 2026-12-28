"""US12411313B2/example-2: wide-angle lens, 17 elements, 14.42 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 14.42 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (135.4658, 2.3, (1.51633, 64.06)),  # 1
    (20.1326, 9.5946, None),
    (91.7378, 0.9, (1.497, 81.61)),
    (32.5112, 5.5896, None),
    (-23.7478, 0.97, (1.437, 95.1)),  # 5
    (-132.1918, 3.0922, (1.87582, 27.64)),
    (-31.0427, 0.9411, None),
    (-21.2807, 0.89, (1.77019, 26.49)),
    (42.4567, 3.0396, (1.93181, 34.82)),
    (-60.4175, 0.2445, None),  # 10
    (104.1025, 1.7912, (1.80139, 45.45)),
    (-113.7149, 3.014, None),
    (INF, 9.3192, None),  # 13: stop
    (-43.5319, 0.97, (1.48, 58.75)),
    (23.2802, 5.66, (1.64206, 59.4)),  # 15
    (-58.0076, 2.5001, None),
    (21.3228, 8.288, (1.497, 81.61)),
    (-24.1592, 1.0, (1.99999, 27.7)),
    (-46.352, 0.1002, None),
    (70.2842, 3.1022, (1.95906, 17.47)),  # 20
    (-86.3315, 1.0414, None),
    (45.4355, 4.5924, (1.497, 81.61)),
    (-32.7076, 0.9, (1.93533, 18.23)),
    (59.3532, 1.1886, None),
    (-247.0741, 1.32, (1.81, 32.59)),  # 25
    (-3152.8894, 3.5, None),
    (209.1553, 2.1711, (1.73944, 54.06)),
    (-97.0585, 1.02, (1.81779, 24.11)),
    (305.0042, 8.0, None),
    (INF, 2.85, (1.5168, 64.2)),  # 30
    (INF, 1.091, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, -3.2217264e-19, 2.8826261e-04, -4.8670394e-05, 2.3921861e-06, 4.7983975e-07, -6.6274091e-08, -1.243852e-09, 5.8447175e-10, -1.1654536e-11, -2.6297903e-12, 1.0923904e-13, 6.0703659e-15, -3.8391895e-16, -5.2387014e-18, 6.3753823e-19, -3.5355256e-21, -4.1434519e-22, 6.8287671e-24),
    2: (0.0, -1.6320941e-19, 2.5013943e-04, -1.8274589e-05, -5.5809382e-06, 1.1106943e-06, 5.7292159e-08, -2.413587e-08, 2.0666004e-11, 2.8142093e-10, -6.3799587e-12, -1.9223738e-12, 6.5171805e-14, 7.7013352e-15, -3.0972389e-16, -1.6772048e-17, 7.3548412e-19, 1.5335538e-20, -7.0448409e-22),
    11: (0.0, 3.0203685e-20, 1.3043267e-05, 9.8227835e-06, -5.7847576e-06, 1.2131705e-06, 5.4052694e-08, -5.8214392e-08, 4.7220019e-09, 1.0294196e-09, -1.5680949e-10, -7.3126205e-12, 2.1100457e-12, -3.4993667e-15, -1.4077797e-14, 3.0342134e-16, 4.3227867e-17, -1.1020174e-18, -4.0361451e-20),
    12: (0.0, 2.013579e-20, 4.1681033e-05, -7.0440542e-06, 3.3254674e-07, 6.3230786e-07, -1.5181496e-07, -4.2672756e-09, 5.1945693e-09, -3.4510562e-10, -7.2512873e-11, 9.2568399e-12, 3.7713993e-13, -9.9270012e-14, 9.5837031e-16, 4.9835125e-16, -1.712204e-17, -9.6386473e-19, 4.7519405e-20),
    25: (0.0, 0.0, 9.9649126e-05, -2.7315266e-05, 3.7386543e-06, 1.0803265e-06, -3.1378214e-07, -1.9430108e-08, 9.8043133e-09, 4.4589016e-11, -1.6889556e-10, 3.9582694e-12, 1.6570338e-12, -6.4822979e-14, -8.7345525e-15, 4.1912476e-16, 1.9978693e-17, -1.0105711e-18, -5.404121e-21),
    26: (0.0, -2.5255583e-19, 1.7086775e-04, -1.0654992e-05, -7.7227643e-06, 3.6275036e-06, -1.7740428e-07, -1.5711822e-07, 2.1759242e-08, 2.7363267e-09, -6.6178352e-10, -8.1581671e-12, 9.3563819e-12, -3.661459e-13, -5.9632446e-14, 4.7489685e-15, 8.1705424e-17, -1.7899238e-17, 4.7871627e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))
