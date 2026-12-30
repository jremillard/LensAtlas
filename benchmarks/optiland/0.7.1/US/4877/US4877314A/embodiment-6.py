"""Endoscope objective, 7 elements, 1.081 to 0.936 mm, f/3.51 to 3.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.047  # no value depends on it

POSITIONS = {  # d9, d15, d17
    1: (0.1891, 0.0408, 0.00339),
    2: (0.1084, 0.1215, 0.003433),
    3: (0.0345, 0.1954, 0.003411),
}


def rows(d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (0.4139, 0.1966, 1.51633),  # 1
        (3.4436, 0.2345, None),
        (0.1934, 0.1449, 1.51633),
        (0.1798, 0.0115, None),
        (INF, 0.0115, None),  # 5
        (-0.1972, 0.0345, 1.58913),
        (0.2367, 0.0207, None),
        (INF, 0.0575, 1.883),
        (INF, d9, None),
        (INF, 0.1023, 1.72916),  # 10
        (-0.2267, 0.0483, 1.84666),
        (-0.3271, 0.0149, None),
        (0.3711, 0.123, 1.618),
        (-0.2685, 0.0345, 1.78472),
        (-0.9654, d15, None),  # 15
        (INF, 0.0805, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4877314A/embodiment-6")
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
