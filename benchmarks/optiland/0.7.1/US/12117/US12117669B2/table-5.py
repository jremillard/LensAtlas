"""Wide-angle lens, 4 elements, 2.06 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (11.3704, -0.010832, -0.00045643, -4.2432e-05, 7.0834e-06, -1.2673e-05, -2.7764e-06, -7.4491e-06, -1.4842e-06, -4.0384e-06),
    2: (-90.0, -0.061937, -0.0013411, 0.00015837, 9.8083e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-43.0159, -0.13595, -0.010762, 0.0015877, 0.00063451, 1.9148e-05, -2.7342e-05, -1.1491e-05, 7.4352e-06, -8.3276e-07),
    4: (-2.0933, -0.15241, -0.010642, 0.001925, -0.0005569, -0.00011988, -2.5422e-05, 3.799e-05, -1.1296e-06, 4.8428e-06),
    5: (6.7198, 0.14169, -0.0080331, 0.0017996, 0.00031029, 3.8363e-05, -0.00018697, 0.00013603, -4.2682e-05, 6.3823e-06),
    6: (-0.9489, 0.18042, 0.014028, 0.017877, 0.00080918, 0.00021263, -6.5535e-05, 3.0236e-05, 4.0484e-05, -8.0132e-06),
    7: (-1.334, -1.087, 0.11244, -0.019674, 0.010338, -0.0023093, -0.0016597, -0.0018806, -0.00087049, -0.00037892),
    8: (-3.0175, -1.0778, 0.11696, -0.048774, 0.018131, -0.0079999, -0.00049231, -0.0028944, -0.00086913, -0.0004296),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.1191, 0.4147, 1.55),  # 1
    (207.2, 0.1967, None),
    (3.192, 0.28, 1.67),
    (3.318, 0.1388, None),
    (-4.1071, 0.9834, 1.55),  # 5
    (-0.7378, 0.042, None),
    (1.2756, 0.42, 1.64),
    (0.5664, 0.5282, None),
    (INF, 0.294, 1.52),
    (INF, 0.2943, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12117669B2/table-5")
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
