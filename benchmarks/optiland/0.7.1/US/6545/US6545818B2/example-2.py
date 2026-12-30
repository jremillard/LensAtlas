"""Zoom lens, 25 elements, 5.5 to 66 mm, f/1.8 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 29
EPD = 0.27  # no value depends on it

POSITIONS = {  # d17, d25, d28, d49
    1: (0.41, 40.89, 6.0, 7.923389),
    2: (15.85, 22.54, 8.91, 7.9198),
    3: (28.63, 8.19, 10.47, 7.932131),
    4: (36.56, 4.64, 6.1, 7.922981),
    5: (38.87, 7.07, 1.35, 7.925747),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0, 5.03e-07, -4.17e-10, -7.887e-14, 8.902e-17),
    16: (-0.1015, -1.798e-07, -2.105e-10, 1.882e-13, -3.18e-16),
}  # fmt: skip


def rows(d17, d25, d28, d49):
    """Surfaces 1 to 49: radius, thickness, index."""
    return [
        (91.876, 2.5, 1.77621),  # 1
        (33.943, 18.53, None),
        (584.679, 2.0, 1.69979),
        (67.875, 12.46, None),
        (-96.69, 2.0, 1.69979),  # 5
        (504.325, 0.2, None),
        (109.371, 9.23, 1.81265),
        (-136.733, 1.3, None),
        (-269.671, 6.1, 1.6052),
        (-74.735, 10.04, None),  # 10
        (-517.527, 2.0, 1.81264),
        (45.318, 12.28, 1.49845),
        (-262.145, 0.2, None),
        (75.948, 13.75, 1.6052),
        (-78.68, 0.2, None),  # 15
        (48.832, 5.53, 1.73234),
        (103.688, d17, None),
        (42.494, 0.8, 1.82017),
        (14.244, 5.67, None),
        (-58.701, 0.42, 1.82017),  # 20
        (37.313, 2.32, None),
        (23.674, 4.77, 1.79191),
        (-41.197, 1.66, None),
        (-26.631, 0.8, 1.88815),
        (87.169, d25, None),  # 25
        (-28.247, 0.8, 1.77621),
        (61.761, 2.45, 1.85501),
        (-225.728, d28, None),
        (INF, 1.2, None),
        (-420.863, 4.5, 1.50014),  # 30
        (-33.924, 0.15, None),
        (98.762, 4.29, 1.50349),
        (-65.89, 0.15, None),
        (43.142, 7.95, 1.48915),
        (-34.445, 1.2, 1.82017),  # 35
        (-2702.937, 30.0, None),
        (-94.554, 3.67, 1.51977),
        (-32.736, 0.15, None),
        (-384.779, 1.2, 1.88814),
        (19.792, 7.27, 1.51825),  # 40
        (-77.624, 0.15, None),
        (165.407, 5.66, 1.50349),
        (-26.268, 1.2, 1.83932),
        (-133.998, 0.15, None),
        (37.833, 6.13, 1.51977),  # 45
        (-44.043, 5.0, None),
        (INF, 30.0, 1.60718),
        (INF, 16.2, 1.51825),
        (INF, d49, None),  # 49
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545818B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
