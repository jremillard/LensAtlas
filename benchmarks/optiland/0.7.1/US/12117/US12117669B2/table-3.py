"""Wide-angle lens, 4 elements, 2.28 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.03, -0.0057949, -0.00045478, -9.567e-05, -1.1034e-05, -2.3345e-05, -1.0391e-05, -1.3581e-05, -6.0319e-06, -6.7475e-06),
    2: (-90.0, -0.10071, -0.0085803, -0.0014588, -0.00015949, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-42.1109, -0.17864, -0.023457, -0.0052909, -0.0012367, -0.0003777, -3.2674e-05, -3.8582e-05, -1.5095e-05, -2.0879e-05),
    4: (-8.5094, -0.21579, -0.025567, -0.0031524, -0.0014397, 0.00017488, 6.0286e-05, -3.5694e-05, -2.4856e-05, 6.9215e-06),
    5: (37.1699, 0.10737, -0.0096431, 0.0048342, -0.0004122, 0.0005215, -0.00010825, -4.3736e-05, -1.6229e-05, 2.873e-05),
    6: (-0.934, 0.19767, 0.023617, 0.020647, 0.001638, -0.00056655, -0.00013527, 8.004e-05, 0.00012381, 1.0149e-06),
    7: (-1.1984, -0.9206, 0.084795, -0.017837, 0.0060006, -0.0011983, 0.00050846, -0.00065964, -0.00024615, -0.0002699),
    8: (-3.3793, -0.94178, 0.099016, -0.03798, 0.012231, -0.0033746, 0.00025186, -0.0013762, -0.00051242, -0.00015913),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.5653, 0.45, 1.55),  # 1
    (12.7388, 0.1291, None),
    (4.8882, 0.3375, 1.67),
    (4.2449, 0.1147, None),
    (-10.8506, 1.1273, 1.55),  # 5
    (-0.8114, 0.045, None),
    (1.6049, 0.5022, 1.64),
    (0.6633, 0.6252, None),
    (INF, 0.315, 1.52),
    (INF, 0.3873, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12117669B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
