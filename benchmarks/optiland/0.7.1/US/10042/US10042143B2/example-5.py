"""Wide-angle lens, 6 elements, 1.51 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.075  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.4252, 0.00065262, -1.7997e-05, 2.3287e-07, -1.6954e-09, 7.1795e-12, -1.6643e-14, 1.6526e-17),
    2: (0.0, 0.00093806, 2.7661e-05, -2.5889e-06, 8.0726e-08, -1.3046e-09, 1.1368e-11, -4.2056e-14),
    3: (-1.2318, -0.0028308, 8.8536e-05, -6.3116e-06, 2.0519e-07, -2.9061e-09, 1.5658e-11, 0.0),
    4: (-1.0761, 0.038617, -0.011602, 0.0092601, -0.0028593, 0.00034535, -1.4886e-05, -1.2354e-06),
    5: (0.32543, 0.0081768, 0.0030838, -0.0017969, 0.00070925, -0.00016635, 2.1033e-05, 0.0),
    6: (89.999, 0.016977, -0.0004684, -0.0012078, 0.00073746, -0.00035064, 4.8271e-05, 2.833e-07),
    8: (-2.8894, 0.013954, -0.007751, -0.088855, 0.24994, -0.46361, 0.28752, 0.0),
    9: (-7.3323, -0.11623, -0.11945, 0.17524, -0.25634, 0.21327, -0.056061, 0.0),
    10: (-9.3765, -0.19252, 0.12161, -0.11937, -0.0024797, 0.15087, -0.069058, 0.0),
    11: (90.0, -0.10167, 0.16124, -0.147, 0.096538, -0.032914, 0.0047323, 0.0),
    12: (-9.9554, 0.0080736, -0.0037224, 0.0016014, -0.00064009, 0.00012091, -7.417e-06, 0.0),
    13: (-0.48007, 0.05443, -0.0086031, 0.0024383, -0.00059825, 6.2784e-05, -1.5117e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.947, 3.819, 1.515),  # 1
    (60.926, 3.422, None),
    (2.573, 2.5, 1.544),
    (0.682, 3.99, None),
    (4.174, 2.092, 1.633),  # 5
    (31.754, 1.226, None),
    (INF, -0.07, None),
    (3.093, 1.002, 1.515),
    (-1.846, 0.05, None),
    (-1.879, 0.4, 1.65),  # 10
    (-144.886, 0.439, None),
    (2.21, 2.5, 1.515),
    (-1.979, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.442, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10042143B2/example-5")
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
