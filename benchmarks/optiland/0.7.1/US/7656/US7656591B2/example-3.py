"""Camera lens, 8 elements, 41.2 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d17
    1: (1.01, 7.01, 55.997767),
    2: (6.66, 1.36, 76.550287),
}


def rows(d4, d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (45.878, 2.5, 1.7725),  # 1
        (26.109, 6.5, None),
        (137.175, 3.8, 1.75692),
        (1000.0, d4, None),
        (85.239, 2.0, 1.49782),  # 5
        (24.833, 17.0, None),
        (51.763, 5.0, 1.816),
        (149.355, d8, None),
        (74.6, 5.0, 1.72916),
        (-50.076, 3.0, None),  # 10
        (INF, 4.0, None),
        (-30.599, 9.3, 1.72825),
        (63.406, 2.0, None),
        (-143.413, 3.5, 1.603),
        (-28.542, 0.1, None),  # 15
        (-465.372, 3.5, 1.7725),
        (-53.935, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7656591B2/example-3")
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
