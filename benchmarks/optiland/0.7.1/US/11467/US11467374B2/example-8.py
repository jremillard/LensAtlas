"""Wide-angle lens, 7 elements, 1.237 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.0155922, 0.00100313, -4.03468e-05, 6.46346e-07, 0.0, 0.0, -8.38726e-07),
    4: (-0.944427, 0.00679046, -0.00310156, 0.00108518, -0.000302745, -1.23572e-05, 7.33385e-06, -8.38726e-07),
    5: (5.8762, 0.000522192, 0.000542377, -0.000720133, 0.0, 0.0, 0.0, 3.54291e-06),
    6: (-25.9555, -0.0260863, 0.00989917, -0.00275212, 0.0, 0.0, 0.0, 3.54291e-06),
    8: (0.0, -0.000552288, -0.00733688, 0.00407958, -0.000580093, -4.3244e-05, -2.11347e-05, 3.54291e-06),
    9: (-0.775978, -0.0672479, -0.0061191, -2.84389e-05, -0.000369123, 8.41616e-05, 2.30042e-05, -1.57856e-05),
    10: (-0.775978, -0.0672479, -0.0061191, -2.84389e-05, -0.000369123, 8.41616e-05, 2.30042e-05, -1.57856e-05),
    11: (15.3266, -0.00330511, -0.00578117, 0.00584613, -0.0014392, -1.76028e-05, 9.24499e-05, -1.37651e-05),
    12: (-0.495214, -0.012227, 0.000419113, 0.000232737, -2.06449e-05, 1.43455e-09, 0.0, 0.0),
    13: (7.31804, 0.017114, -0.00495215, 0.000619075, -9.34095e-06, -1.84779e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.7421, 0.7873, 1.8042),  # 1
    (4.8914, 2.8311, None),
    (4.776, 0.7528, 1.53345),
    (1.009, 1.8563, None),
    (6.7539, 2.5316, 1.6397),  # 5
    (-4.5979, 0.063, None),
    (INF, 0.6509, None),
    (4.3278, 0.9999, 1.6397),
    (0.9568, 0.005, 1.56732),
    (0.9568, 1.9489, 1.53345),  # 10
    (-8.8333, 0.1001, None),
    (3.4477, 1.7619, 1.55332),
    (-7.9843, 1.3761, None),
    (INF, 0.75, 1.5168),
    (INF, 0.125, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11467374B2/example-8")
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
