"""Camera lens, 6 elements, 1.8 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.092  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.0, 1.2, 1.5168),  # 1
    (5.0, 3.52, None),
    (-573.0, 0.8, 1.5168),
    (2.79, 3.06, None),
    (23.05, 1.55, 1.8348),  # 5
    (-11.08, 1.92, None),
    (INF, 0.13, None),
    (-11.91, 2.79, 1.755),
    (-5.3, 0.15, None),
    (5.42, 2.81, 1.713),  # 10
    (-3.5, 1.76, 1.9229),
    (-16.53, 2.22, None),
    (INF, 0.4, 1.5168),
    (INF, 0.25, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7580205B2/example-3")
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
