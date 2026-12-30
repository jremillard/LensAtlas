"""Zoom lens, 12 elements, -29.354 to 4.478 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.22  # no value depends on it

POSITIONS = {  # d15, d18, d21, d36
    1: (2.975, 1.641, 13.084, 0.929544),
    2: (0.535, 8.131, 9.034, 0.920397),
    3: (3.036, 12.177, 2.486, 0.901769),
}


def rows(d15, d18, d21, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (INF, 0.4607, 1.51633),  # 1
        (INF, 0.7259, None),
        (INF, 0.3041, 1.51633),
        (INF, 0.2488, 1.54869),
        (INF, 0.0553, None),  # 5
        (-55.9283, 0.9214, 1.51823),
        (-3.0406, 0.2856, None),
        (5.2538, 1.0135, 1.6223),
        (-5.2538, 0.5068, None),
        (-6.6535, 0.82, 1.74),  # 10
        (2.2151, 1.677, 1.53256),
        (-8.8501, 2.1837, None),
        (-17.2763, 1.3637, 1.53256),
        (-5.1617, 0.4515, None),
        (INF, d15, None),  # 15
        (14.9747, 3.5843, 1.51633),
        (-14.9747, 1.8428, 1.5927),
        (INF, d18, None),
        (-50.0829, 0.9214, 1.6968),
        (3.8128, 1.3821, 1.834),  # 20
        (7.1344, d21, None),
        (INF, 0.4118, None),
        (-54.2046, 1.169, 1.76182),
        (27.3666, 1.5864, 1.72916),
        (-16.9711, 0.3937, None),  # 25
        (20.4547, 1.4578, 1.7),
        (51.9027, 15.7312, None),
        (INF, 1.3821, None),
        (INF, 21.9755, 1.54869),
        (INF, 0.0921, None),  # 30
        (INF, 0.9214, 1.52287),
        (INF, 5.4363, None),
        (INF, 1.3821, 1.51633),
        (INF, 10.0341, None),
        (INF, 0.3686, 1.51633),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5276760A/embodiment-6")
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
