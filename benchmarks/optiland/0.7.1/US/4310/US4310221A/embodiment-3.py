"""Zoom lens, 6 elements, 94.276 to 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10
    1: (7.0, 68.46646),
    2: (12.5, 52.39019),
}


def rows(d5, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (37.359, 6.0, 1.58913),  # 1
        (93.471, 0.15, None),
        (54.505, 8.0, 1.7725),
        (-90.008, 2.0, 1.72825),
        (98.768, d5, None),  # 5
        (-90.867, 1.5, 1.6968),
        (30.044, 6.44, None),
        (132.58, 1.5, 1.64328),
        (26.314, 8.0, 1.713),
        (-60.71, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310221A/embodiment-3")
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
