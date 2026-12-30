"""Wide-angle lens, 8 elements, 1.561 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.003193416, 9.554737e-05, -1.084261e-06, -1.62367e-08, 0.0, 0.0),
    4: (-0.5946923, 0.001097151, -0.001140715, -2.692835e-06, 0.0, 0.0, 0.0),
    5: (0.0, 0.005392646, -0.000212812, 0.0001109395, 0.0, 0.0, 0.0),
    6: (0.0, 0.008431665, -0.001865906, 0.001096699, -0.0001324815, 0.0, 0.0),
    9: (0.0, -0.008000093, -0.0007418117, -0.0003789986, 0.0, 0.0, 0.0),
    10: (-0.007678857, 0.005197852, -0.000433663, 4.24871e-05, 0.0, 0.0, 0.0),
    11: (0.0, 0.002699705, 0.0002101115, 0.0, 0.0, 0.0, 0.0),
    12: (-0.1112244, 0.007904455, 0.0002555279, 6.614624e-05, 0.0, 0.0, 0.0),
    13: (-0.1112244, 0.01090446, 0.0002555279, 6.614624e-05, 0.0, 0.0, 0.0),
    14: (0.0, 0.02373828, -0.004431287, 0.0006352887, -3.096743e-05, 0.0, 0.0),
    15: (0.0, 0.01150292, -0.002334855, 5.901769e-05, 0.0, 0.0, 0.0),
    16: (0.0, -0.01317595, 0.00400107, -0.0009673882, 9.604736e-05, -3.354162e-06, 1.175249e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.907, 1.0, 1.804),  # 1
    (4.399, 2.475, None),
    (15.517, 1.25, 1.545),
    (1.868, 1.702, None),
    (40.237, 2.536, 1.661),  # 5
    (-6.709, 0.622, None),
    (INF, 0.03, None),
    (INF, 0.56, None),
    (-21.799, 1.863, 1.553),
    (-2.541, 0.184, None),  # 10
    (19.877, 1.645, 1.661),
    (2.818, 0.02, 1.502),
    (2.818, 2.995, 1.545),
    (-3.999, 0.1, None),
    (-10.662, 0.63, 1.545),  # 15
    (-86.2, 0.1, None),
    (INF, 0.7, 1.517),
    (INF, 1.592, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11231561B2/table-13")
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
