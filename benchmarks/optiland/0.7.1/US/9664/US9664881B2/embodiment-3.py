"""Miniature camera lens, 6 elements, 4.6 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.64, 0.0245464, 0.016185, 0.0136204, -0.0270196, 0.0191114, 0.0),
    2: (0.0, -0.0192378, 0.0517646, -0.0852691, 0.0805386, -0.0229711, 0.0),
    3: (-1.0, 0.00013367, 0.0568104, -0.0999003, 0.1332, -0.0605658, 0.0),
    4: (1.9, 0.0102231, 0.100893, -0.151655, 0.196161, -0.0540377, 0.0),
    5: (-30.0, -0.0612335, 0.0167148, -0.00608669, 0.00609407, 0.00193812, 0.0),
    6: (-26.0, -0.0431565, -0.0424956, 0.0315261, 0.00261258, -0.00273656, 0.0),
    7: (0.0, 0.013359, -0.0444689, -0.00110441, 0.00428662, -0.00074129, 0.0),
    8: (0.0, -0.00339336, -0.00321559, -0.00565026, 0.00281949, -0.000392578, 0.0),
    9: (-5.25, -0.0337622, -0.109649, 0.0823252, -0.02407, 0.00330261, -0.000181479),
    10: (-32.5, -0.0775355, -0.0232723, 0.0203913, -0.00437148, 0.000384493, -1.21688e-05),
    11: (-70.82, -0.138043, 0.042358, -0.00570351, 0.000390592, -1.31907e-05, 1.72094e-07),
    12: (-11.43, -0.0410702, 0.00878943, -0.0012988, 6.46331e-05, 3.26707e-06, -2.94627e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.443, 0.63, 1.4971),  # 1
    (5.469, 0.15, None),
    (3.55, 0.22, 2.00178),
    (2.77, 0.56, None),
    (-9.091, 0.42, 1.54358),  # 5
    (-13.455, 0.24, None),
    (11.874, 0.45, 1.54358),
    (75.764, 0.35, None),
    (45.952, 0.47, 1.63548),
    (73.287, 0.1, None),  # 10
    (2.602, 0.52, 1.54358),
    (1.426, 0.44, None),
    (INF, 0.21, 1.5168),
    (INF, 0.34, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9664881B2/embodiment-3")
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
