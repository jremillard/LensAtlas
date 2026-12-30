"""Endoscope objective with two magnifications, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d19
    1: (1.418, 0.258, 0.03736102),
    2: (0.341, 1.336, 0.0359635),
}


def rows(d7, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.2725, 1.883),  # 1
        (0.8433, 0.5313, None),
        (INF, 5.6221, 1.8061),
        (INF, 0.3747, None),
        (10.4346, 0.1703, 1.69895),  # 5
        (INF, 0.6812, 1.51633),
        (-28.4076, d7, None),
        (2.2975, 1.7029, 1.755),
        (-4.4762, 0.5449, None),
        (-1.5633, 0.2725, 1.69895),  # 10
        (-4.5349, 0.1703, None),
        (10.6392, 0.8174, 1.72916),
        (3.9362, 0.0681, None),
        (INF, d14, None),
        (INF, 0.4223, 1.514),  # 15
        (INF, 1.3623, None),
        (INF, 0.5449, 1.51633),
        (INF, 0.5449, 1.52),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943959B2/embodiment-2")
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
