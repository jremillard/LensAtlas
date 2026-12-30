"""Wide-angle lens, 6 elements, 1.49 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.074  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-28.8419, 0.26776, -0.27172, 0.20851, -0.11297, 0.042399, -0.010714, 0.0017336, -0.00016204, 6.665e-06),
    2: (9.1469, 0.52503, -0.34264, 0.075457, -0.38749, 2.2809, -4.1384, 3.6341, -1.5602, 0.25887),
    3: (-99.0, 0.035466, -0.19718, 0.75275, -1.678, 2.0649, -1.4487, 0.52833, -0.058102, -0.010699),
    4: (50.4661, 0.074106, -0.26304, 1.7061, -6.671, 15.623, -22.894, 20.801, -10.749, 2.4278),
    6: (-0.3325, 0.059616, -2.0183, 37.093, -412.83, 2789.9, -11712.0, 29761.0, -41933.0, 25089.0),
    7: (3.0066, -0.19749, 0.25231, -0.46121, -0.98103, 4.1363, -9.9708, 15.302, -11.624, 2.0645),
    8: (32.9551, -1.0373, 1.8806, -3.9162, 3.6528, 2.2678, -2.3512, -42.522, 97.683, -60.016),
    9: (-33.6039, -0.62142, 1.9416, -5.3233, 10.55, -14.055, 11.915, -6.049, 1.6789, -0.19865),
    10: (-99.0, -0.30099, 1.3063, -3.9997, 7.8637, -10.026, 8.2133, -4.1519, 1.1765, -0.14289),
    11: (0.0858, -0.31983, 0.9419, -2.0287, 3.3945, -3.9898, 3.0999, -1.4762, 0.38562, -0.042129),
    12: (-2.2874, -0.14537, -0.1271, 0.213, -0.13782, 0.049602, -0.010642, 0.0013544, -9.4296e-05, 2.7576e-06),
    13: (-1.9254, -0.24371, 0.13958, -0.053528, 0.015299, -0.0034859, 0.00059418, -6.6974e-05, 4.3073e-06, -1.1821e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.4978, 0.4254, 1.55),  # 1
    (4.2552, 0.887, None),
    (-50.2403, 0.2852, 1.68),
    (-7.2998, 0.47, None),
    (INF, 0.0367, None),  # 5
    (2.3705, 0.8291, 1.55),
    (-1.8815, 0.2613, None),
    (-5.6846, 0.21, 1.68),
    (1.6255, 0.0371, None),
    (2.4356, 0.7422, 1.55),  # 10
    (-1.6978, 0.7484, None),
    (0.6638, 0.2989, 1.55),
    (0.5837, 0.7133, None),
    (INF, 0.21, 1.52),
    (INF, 0.0451, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11709341B2/table-9")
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
