"""Zoom lens, 12 elements, -124.214 to 3.767 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.19  # no value depends on it

POSITIONS = {  # d15, d18, d21, d36
    1: (2.975, 1.641, 13.085, 0.929852),
    2: (0.535, 8.132, 9.034, 0.934269),
    3: (3.036, 12.178, 2.487, 0.94605),
}


def rows(d15, d18, d21, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (INF, 0.4607, 1.51633),  # 1
        (INF, 0.7259, None),
        (INF, 0.3041, 1.51633),
        (INF, 0.2488, 1.54869),
        (INF, 0.0553, None),  # 5
        (-55.933, 0.9215, 1.51823),
        (-3.0409, 0.2857, None),
        (5.2543, 1.0136, 1.6223),
        (-5.2543, 0.5068, None),
        (-6.654, 0.8201, 1.74),  # 10
        (2.2152, 1.6771, 1.53256),
        (-8.8508, 2.1839, None),
        (-17.2778, 1.3638, 1.53256),
        (-5.1621, 0.4515, None),
        (INF, d15, None),  # 15
        (14.9759, 3.5846, 1.51633),
        (-14.9759, 1.843, 1.5927),
        (INF, d18, None),
        (-50.0871, 0.9215, 1.6968),
        (3.8131, 1.3822, 1.834),  # 20
        (7.135, d21, None),
        (INF, 0.4118, None),
        (75.3209, 1.3822, 1.50137),
        (-14.8764, 0.2764, None),
        (26.5985, 2.3037, 1.72),  # 25
        (-9.3973, 0.645, 1.7495),
        (51.907, 15.7325, None),
        (INF, 1.3822, None),
        (INF, 21.9773, 1.54869),
        (INF, 0.0921, None),  # 30
        (INF, 0.9215, 1.52287),
        (INF, 5.4367, None),
        (INF, 1.3822, 1.51633),
        (INF, 10.0349, None),
        (INF, 0.3686, 1.51633),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5276760A/embodiment-7")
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
