"""Camera lens, 11 elements, 45.003 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d18, d24
    1: (15.285, 2.006026),
    2: (16.729, 2.006177),
    3: (20.204, 2.005979),
}


def rows(d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (45.691, 6.3, 1.71615),  # 1
        (-227.338, 0.45, None),
        (19.461, 3.95, 1.48915),
        (14.454, 5.28, None),
        (-41.998, 2.6, 1.67158),  # 5
        (23.287, 5.26, None),
        (-105.001, 6.83, 1.48915),
        (30.998, 3.8, 1.85504),
        (-278.888, 3.54, None),
        (INF, 5.05, None),  # 10
        (-170.607, 5.75, 1.48915),
        (-20.391, 2.45, 1.63004),
        (-32.789, 8.416, None),
        (-48.133, 2.7, 1.80642),
        (45.114, 6.69, 1.48915),  # 15
        (-39.276, 7.688, None),
        (124.02, 7.67, 1.49845),
        (-41.313, d18, None),
        (59.593, 6.42, 1.48915),
        (-1030.16, 2.0, None),  # 20
        (INF, 18.5, 1.51825),
        (INF, 1.0, None),
        (INF, 50.5, 1.69979),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936779A/embodiment-1")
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
