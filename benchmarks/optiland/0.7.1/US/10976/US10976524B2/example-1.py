"""Wide-angle lens, 5 elements, 2.09 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-66.98, 0.32691, -0.31984, 0.37305, -0.34073, 0.21485, -0.079942, 0.012209),
    3: (-99.536, 0.59362, -0.0068637, -2.6524, 11.213, -21.791, 21.743, -8.7842),
    5: (11.551, -0.011537, -0.19254, 0.32205, 0.99905, -11.465, 24.855, -16.141),
    6: (-0.87167, 0.18579, -1.1648, 4.0613, -10.525, 16.987, -15.507, 5.8177),
    7: (-2.0205, -0.053616, -0.66716, 2.3951, -5.1253, 6.3616, -4.2605, 1.1369),
    8: (-1.5638, -0.20622, 0.22264, -0.27214, 0.28447, -0.21326, 0.093521, -0.018213),
    9: (3.8804, 0.15541, -0.24171, 0.38544, -0.31944, 0.13276, -0.022723, 9.1738e-05),
    10: (-2.0116, 0.11737, -0.26197, 0.28842, -0.1976, 0.10415, -0.0338, 0.0045385),
    11: (-26.686, -0.033118, -0.23778, 0.30306, -0.19695, 0.068642, -0.011896, 0.00080549),
    12: (-4.3636, -0.13892, 0.062658, -0.016139, 0.0010313, 0.00043493, -0.00010449, 7.1313e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-3.571, 0.289, 1.54),
    (33.515, 0.652, None),
    (INF, -0.007, None),
    (4.183, 0.869, 1.54),  # 5
    (-1.23, 0.03, None),
    (3.209, 0.262, 1.66),
    (1.542, 0.363, None),
    (-4.166, 0.986, 1.54),
    (-0.877, 0.099, None),  # 10
    (1.984, 0.474, 1.66),
    (0.729, 0.5, None),
    (INF, 0.21, 1.52),
    (INF, 0.381, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10976524B2/example-1")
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
