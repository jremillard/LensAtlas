"""Camera lens, 11 elements, 45.042 mm, f/2.83. Optiland 0.7.1.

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

POSITIONS = {  # d18, d26
    1: (11.1791, 2.5318),
    2: (12.4568, 2.531675),
    3: (15.3845, 2.532377),
    4: (23.5175, 2.534278),
    5: (34.4631, 2.539065),
}


def rows(d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (33.8021, 10.05, 1.71615),  # 1
        (238.628, 0.15, None),
        (24.4769, 4.265, 1.48915),
        (17.4158, 6.739, None),
        (-131.6, 3.122, 1.76167),  # 5
        (18.0712, 6.925, None),
        (-777.9072, 6.0, 1.48915),
        (26.127, 3.55, 1.85504),
        (INF, 5.5, None),
        (INF, 8.554, None),  # 10
        (-51.5023, 8.0, 1.48915),
        (-21.7746, 2.77, 1.72733),
        (-40.3016, 7.247, None),
        (-67.8304, 1.996, 1.81077),
        (54.5438, 6.45, 1.48915),  # 15
        (-34.3833, 0.15, None),
        (71.6619, 7.466, 1.49845),
        (-46.2821, d18, None),
        (59.3408, 7.224, 1.48915),
        (INF, 2.7, None),  # 20
        (INF, 5.26, None),
        (INF, 47.0, 1.57124),
        (INF, 1.0, 1.51825),
        (INF, 2.91, None),
        (INF, 0.9, 1.52736),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936779A/embodiment-9")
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
