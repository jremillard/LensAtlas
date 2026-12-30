"""Miniature camera lens, 6 elements, 3.73 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-27.5458, 0.182754, -0.170924, 0.1667, -0.0930687, 0.0490855, -0.023955),
    2: (-1.0, -0.0312646, 0.0179123, 0.0185154, 0.186333, -0.562962, 0.320589),
    3: (-9.80898, -0.0473071, -0.136338, 0.380691, -1.24584, 1.41232, -0.699005),
    4: (-1.0, -0.113135, -0.161135, 0.33092, -0.692339, 0.454029, -0.116216),
    6: (-1.0, -0.132644, -0.032413, 0.270111, -0.647992, 0.350501, 0.0),
    7: (34.0892, -0.133611, -0.0123323, 0.0925946, -0.202492, 0.00801397, 0.0),
    8: (49.9725, -0.0664159, 0.0593563, -0.186895, 0.275521, -0.222954, 0.0497004),
    9: (0.169625, -0.0316735, -0.00121053, -0.0130948, -0.00541875, 0.0, 0.0),
    10: (0.258999, 0.0435393, 0.0022438, -0.00333553, 0.0012338, 0.0, 0.0),
    11: (-3.24811, -0.148087, 0.153978, -0.133516, 0.070553, -0.0142785, 0.000782198),
    12: (-1.0, -0.0660962, -0.015001, 0.00859726, -0.0012189, -2.57862e-06, 4.29108e-05),
    13: (-6.54612, -0.0685887, 0.0231571, -0.00802445, 0.00160084, -0.000181849, 8.93878e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.63001, 0.463, 1.53),  # 1
    (4.0677, 0.136, None),
    (2.44319, 0.329, 1.53),
    (17.4867, 0.015, None),
    (INF, 0.196, None),  # 5
    (-5.9057, 0.25, 1.634),
    (5.4763, 0.167, None),
    (12.1834, 0.538, 1.544),
    (-2.49433, 0.565, None),
    (-1.53833, 0.526, 1.544),  # 10
    (-0.82277, 0.116, None),
    (33.8022, 0.641, 1.544),
    (1.00828, 0.7, None),
    (INF, 0.21, 1.517),
    (INF, 0.417, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477431B2/embodiment-4")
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
