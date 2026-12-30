"""Telephoto lens with inner focusing, I, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d8, d11, d13
    1: (0.132, 0.1551, 0.3057798),
    2: (0.2254, 0.0617, 0.2948597),
}


def rows(d8, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (0.3488, 0.0482, 1.48749),  # 1
        (-0.4895, 0.0199, None),
        (-0.4278, 0.0126, 1.72342),
        (1.7887, 0.0029, None),
        (0.2946, 0.033, 1.48749),  # 5
        (33.865, 0.0617, None),
        (0.1607, 0.0185, 1.58913),
        (0.1294, d8, None),
        (0.3936, 0.0101, 1.7552),
        (-130.8662, 0.0076, 1.66755),  # 10
        (0.1989, d11, None),
        (0.2116, 0.0126, 1.7552),
        (0.2193, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4240703A/example-i")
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
