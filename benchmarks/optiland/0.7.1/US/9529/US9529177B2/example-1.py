"""Miniature camera lens, 5 elements, 3.98 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    2: (0.4062608, 0.066845892, -1.1672219, 3.2751738, 3.0280456, -42.748299, 114.08478, -148.76682, 98.427775, -26.523462),
    3: (-13.264623, -0.11906717, 0.2010233, -2.7279787, 12.856991, -34.076281, 53.351305, -49.061931, 24.677476, -5.3082036),
    4: (15.018909, -0.028548716, 1.3837409, -2.6665883, -5.0900304, 30.494654, -59.566862, 61.899306, -33.974146, 7.7115783),
    5: (-11.000009, 0.17362114, 0.46656269, -2.0818076, 5.7429621, -13.287926, 22.382896, -23.846225, 14.396576, -3.7465075),
    6: (-1.59147306, -0.25895925, 1.9822934, -8.1603559, 24.762588, -51.329627, 70.41676, -60.036367, 28.495263, -5.7318709),
    7: (-4.6826522, -1.1445841, 2.3372792, -2.0740479, 1.6089639, -4.607822, 11.004109, -12.52155, 6.7714644, -1.4304676),
    8: (8.1948068, -0.10019513, 2.3105361, -10.979934, 25.500741, -35.106918, 30.1182, -15.798327, 4.6108156, -0.56948488),
    9: (-10.9999907, -0.33245143, 0.33921098, -0.20186301, 0.29119495, -0.39318287, 0.27695668, -0.092038045, 0.0037785835, 0.0037313039),
    10: (-1.87054885, 0.095601932, -0.23972682, 0.66282982, -1.2979349, 1.5240432, -1.0934613, 0.4744932, -0.11425897, 0.011674273),
    11: (-10.9999973, 0.012495906, -0.0035943822, 0.038650941, -0.20292572, 0.28972915, -0.20471669, 0.079861661, -0.016443269, 0.0013904129),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0803, None),  # 1
    (2.0328, 0.6818, 1.54488),
    (-2.8652, 0.1, None),
    (-5.2661, 0.25, 1.63351),
    (6.41, 0.6756, None),  # 5
    (-0.9842, 0.3638, 1.54488),
    (-0.7266, 0.1006, None),
    (-11.5366, 0.5048, 1.63351),
    (11.2855, 0.326, None),
    (-3.7727, 0.5442, 1.54488),  # 10
    (5.5198, 0.5, None),
    (INF, 0.21, 1.5168),
    (INF, 0.4586, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9529177B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
