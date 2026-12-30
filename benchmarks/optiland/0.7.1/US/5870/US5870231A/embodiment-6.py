"""Zoom lens, 12 elements, 9.114 to 71.949 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 37.858, 4.36, 14.908355),
    2: (23.6392, 15.7186, 1.6631, 17.606162),
    3: (37.858, 1.5, 5.7098, 13.55708),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (85.967, 2.0, 1.81264),  # 1
        (48.7508, 7.1493, 1.57098),
        (-499.7847, 0.1, None),
        (43.3093, 4.9822, 1.59446),
        (149.3725, d5, None),  # 5
        (417.8876, 1.2, 1.73234),
        (13.0492, 5.137, None),
        (-24.5041, 1.2, 1.50558),
        (52.8681, 0.15, None),
        (25.8541, 4.3158, 1.84281),  # 10
        (80.7541, d11, None),
        (INF, 1.0, None),
        (46.3648, 10.3139, 1.82017),
        (-80.7457, 6.6521, None),
        (-13.5421, 1.5, 1.59667),  # 15
        (60.8714, 0.15, None),
        (31.8959, 8.033, 1.49845),
        (-18.0958, d18, None),
        (75.8589, 2.5, 1.57098),
        (-47.3959, 0.15, None),  # 20
        (32.7892, 2.5, 1.57098),
        (-65.0876, 1.4258, None),
        (-23.7784, 1.5, 1.65258),
        (-47.6853, 2.0, None),
        (INF, 5.0, 1.51825),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5870231A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
print(json.dumps(out))
