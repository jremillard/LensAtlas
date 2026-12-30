"""Wide-angle lens, 9 elements, 1.49 to 2.94 mm, f/6.7 to 17.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.074  # no value depends on it

POSITIONS = {  # d12, d14, d24
    1: (0.35, 2.54649, -0.048049),
    2: (2.39649, 0.5, 0.027224),
}


def rows(d12, d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.4, 1.883),  # 1
        (0.9925, 0.6239, None),
        (INF, 0.62, 1.51633),
        (INF, 0.03, None),
        (INF, 0.4, 1.51633),  # 5
        (INF, 0.2, None),
        (INF, 0.3, 1.84666),
        (2.252, 0.7, 1.51742),
        (-2.252, 0.05, None),
        (4.0594, 1.0635, 1.60342),  # 10
        (-2.5841, 0.05, None),
        (INF, d12, None),
        (-3.5618, 0.35, 1.883),
        (3.5618, d14, None),
        (-42.9033, 0.742, 1.72916),  # 15
        (-3.9283, 0.05, None),
        (3.9283, 0.742, 1.72916),
        (42.9033, 0.5016, None),
        (-6.1532, 0.3, 1.84666),
        (6.1532, 0.866, 1.741),  # 20
        (-9.199, 3.9444, None),
        (INF, 2.8, 1.51633),
        (INF, 0.7, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6252723B1/embodiment-1")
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
out["ih_1"] = None  # this program cannot calculate it
out["ih_2"] = None  # this program cannot calculate it
print(json.dumps(out))
