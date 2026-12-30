"""Wide-angle lens, 6 elements, 1.25 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.062  # no value depends on it

ROWS = [  # radius, thickness, index
    (18.328381, 1.831, 1.729),  # 1
    (2.729992, 2.285, None),
    (13.790212, 0.8, 1.805),
    (2.145045, 0.707, None),
    (9.351828, 3.6, 1.847),  # 5
    (-12.870878, 0.5, None),
    (8.083978, 1.779, 1.697),
    (-5.083981, 0.0, None),
    (INF, 1.152, None),
    (4.207291, 1.715, 1.729),  # 10
    (-1.707381, 0.01, None),
    (-1.707381, 0.6, 1.847),
    (-25.782208, 0.5, None),
    (INF, 0.15, 1.517),
    (INF, 0.5, None),  # 15
    (INF, 0.3, 1.517),
    (INF, 0.748, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456763B2/example-5")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
