"""Zoom projector lens 15.21 to 18 mm F/2, embodiment 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 16
EPD = 0.76  # no value depends on it

POSITIONS = {  # d6, d12, d15
    1: (21.69, 1.29, 4.89),
    2: (12.76, 2.83, 4.88),
    3: (5.19, 4.37, 4.86),
}


def rows(d6, d12, d15):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (175.392, 4.0, 1.81185),  # 1
        (1216.091, 0.1, None),
        (103.026, 3.0, 1.48898),
        (37.616, 6.82, None),
        (149.173, 3.0, 1.48898),  # 5
        (44.139, d6, None),
        (97.03, 2.0, 1.78968),
        (46.636, 41.36, None),
        (182.431, 2.0, 1.81028),
        (-168.869, 0.2, None),  # 10
        (57.339, 2.5, 1.70384),
        (-271.234, d12, None),
        (-315.053, 2.0, 1.70384),
        (-60.802, 1.5, 1.78968),
        (17.288, d15, None),  # 15
        (51.211, 2.5, 1.81028),
        (-518.42, 17.98, None),
        (-198.766, 4.37, 1.78968),
        (-26.525, 0.15, None),
        (-123.791, 5.0, 1.72305),  # 20
        (-21.176, 2.0, 1.81028),
        (127.513, 2.58, None),
        (-133.068, 1.4, 1.70384),
        (33.241, 8.0, 1.48898),
        (-42.005, 0.15, None),  # 25
        (257.124, 3.0, 1.72305),
        (-6394.503, 0.5, None),
        (65.985, 5.0, 1.72305),
        (-118.482, 2.0, None),
        (INF, 40.0, 1.74753),  # 30
        (INF, 25.0, 1.74753),
        (INF, 6.974971, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989939B2/embodiment-8")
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
