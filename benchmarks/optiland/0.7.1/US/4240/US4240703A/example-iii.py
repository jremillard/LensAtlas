"""Telephoto lens with inner focusing, III, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.042  # no value depends on it

POSITIONS = {  # d8, d11, d14
    1: (0.0804, 0.1662, 0.3010629),
    2: (0.1596, 0.087, 0.2902475),
}


def rows(d8, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (0.4293, 0.0253, 1.48749),  # 1
        (1.8527, 0.0015, None),
        (0.287, 0.0507, 1.48749),
        (-1.0759, 0.0166, None),
        (-0.9899, 0.0152, 1.7552),  # 5
        (1.3118, 0.0917, None),
        (0.1395, 0.0096, 1.58913),
        (0.1232, d8, None),
        (0.3984, 0.0101, 1.7552),
        (1.7566, 0.0076, 1.66755),  # 10
        (0.1965, d11, None),
        (0.2569, 0.0152, 1.69895),
        (2.0522, 0.0076, 1.72342),
        (0.2728, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4240703A/example-iii")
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
print(json.dumps(out))
