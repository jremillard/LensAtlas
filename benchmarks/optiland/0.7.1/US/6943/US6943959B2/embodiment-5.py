"""Endoscope objective with two magnifications, embodiment 5. Optiland 0.7.1.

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
    1: (1.172, 0.24, -0.0300776),
    2: (0.317, 1.096, -0.03279357),
}


def rows(d7, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.2536, 1.883),  # 1
        (0.8284, 0.4945, None),
        (INF, 2.6161, 1.8061),
        (INF, 0.3487, None),
        (-3.6473, 0.1585, 1.69895),  # 5
        (INF, 0.6339, 1.51633),
        (-1.8499, d7, None),
        (2.8793, 1.5848, 1.755),
        (-2.4945, 0.5071, None),
        (-1.4549, 0.2536, 1.69895),  # 10
        (-4.2204, 0.1585, None),
        (9.196, 0.7607, 1.72916),
        (6.3856, 0.0634, None),
        (INF, d14, None),
        (INF, 0.393, 1.514),  # 15
        (INF, 1.2679, None),
        (INF, 0.5071, 1.51633),
        (INF, 0.5071, 1.52),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943959B2/embodiment-5")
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
