"""Endoscope objective with zoom, 5 elements, 1.83 to 2.13 mm, f/8.9 to 12.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.092  # no value depends on it

POSITIONS = {  # d9, d12, d21
    1: (0.2, 2.2, 0.083),
    2: (2.09, 0.31, 0.1605),
}


def rows(d9, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.38, 1.883),  # 1
        (1.06, 0.72, None),
        (INF, 0.4, 1.52287),
        (INF, 0.03, None),
        (INF, 0.62, 1.514),  # 5
        (INF, 0.05, None),
        (3.186, 1.51, 1.72916),
        (-2.366, 0.05, None),
        (INF, d9, None),
        (INF, 0.28, 1.59551),  # 10
        (2.92, 0.18, None),
        (INF, d12, None),
        (INF, -0.08, None),
        (4.296, 1.8, 1.72916),
        (-2.035, 0.32, 1.84666),  # 15
        (-5.875, 2.09, None),
        (INF, 1.2, 1.51633),
        (INF, 0.01, 1.56384),
        (INF, 1.2, 1.53172),
        (INF, 0.03, 1.56384),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6252723B1/embodiment-8")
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
print(json.dumps(out))
