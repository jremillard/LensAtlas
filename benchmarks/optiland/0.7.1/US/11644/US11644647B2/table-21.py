"""Miniature camera lens, 7 elements, 4.2 mm, f/1.680. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7517, 0.0167, 0.0218, -0.0308, 0.0122, 0.045, -0.0708, 0.0409, -0.0088, 0.0),
    2: (34.832, -0.0755, 0.1989, -0.3733, 0.5214, -0.513, 0.3178, -0.1083, 0.0151, 0.0),
    3: (-2.6402, -0.1515, 0.3308, -0.4895, 0.5339, -0.4166, 0.2235, -0.0704, 0.0093, 0.0),
    4: (-0.5069, -0.0857, 0.1535, -0.0035, -0.4469, 0.9403, -0.9224, 0.4651, -0.0943, 0.0),
    5: (0.0, -0.0679, 0.0488, -0.1888, 0.3474, -0.4437, 0.3431, -0.1418, 0.0251, 0.0),
    6: (0.0, -0.09, -0.0268, 0.1418, -0.3475, 0.412, -0.3072, 0.1379, -0.0272, 0.0),
    7: (25.097, -0.1247, -0.1915, 0.4352, -0.6101, 0.6141, -0.4745, 0.2289, -0.0464, 0.0),
    8: (-99.0, 0.011, -0.4269, 0.5921, -0.5748, 0.4876, -0.2996, 0.1034, -0.0143, 0.0),
    9: (-68.611, 0.0834, -0.1663, -0.271, 0.6084, -0.449, 0.1594, -0.0274, 0.0018, 0.0),
    10: (2.9309, 0.2443, -0.5003, 0.3866, -0.1596, 0.039, -0.0058, 0.0005, -2e-05, 0.0),
    11: (-99.0, 0.1262, -0.2305, 0.1843, -0.0988, 0.0321, -0.0059, 0.0006, -2e-05, 0.0),
    12: (-3.6172, 0.1432, -0.1567, 0.0947, -0.0381, 0.0102, -0.0017, 0.0002, -6e-06, 0.0),
    13: (-2.5851, -0.0853, -0.0998, 0.1236, -0.0546, 0.0131, -0.0018, 0.0001, -4e-06, 0.0),
    14: (-1.0626, -0.3198, 0.227, -0.1315, 0.0571, -0.0175, 0.0036, -0.0005, 3e-05, -1e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.726735, 0.698185, 1.546),  # 1
    (13.25202, 0.066759, None),
    (5.51026, 0.18, 1.667),
    (2.56553, 0.394364, None),
    (8.494554, 0.429258, 1.546),  # 5
    (7.877619, 0.205752, None),
    (6.709784, 0.303462, 1.546),
    (26.70168, 0.260598, None),
    (-3.30097, 0.260736, 1.667),
    (-4.37166, 0.096789, None),  # 10
    (5.420612, 0.504951, 1.546),
    (-1.71566, 0.279179, None),
    (-3.94342, 0.3, 1.546),
    (1.572783, 0.214183, None),
    (INF, 0.11, 1.518),  # 15
    (INF, 0.77, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11644647B2/table-21")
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
