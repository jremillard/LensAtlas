"""Wide-angle lens, 6 elements, 1.34 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.066  # no value depends on it

ROWS = [  # radius, thickness, index
    (25.829257, 0.9, 1.729),  # 1
    (3.41547, 3.004, None),
    (39.01186, 3.015, 1.805),
    (2.721369, 0.664, None),
    (10.607716, 3.6, 1.847),  # 5
    (-13.048816, 0.5, None),
    (8.567473, 3.412, 1.697),
    (-5.567471, 0.0, None),
    (INF, 0.745, None),
    (4.533182, 2.216, 1.729),  # 10
    (-2.033179, 0.01, None),
    (-2.033179, 0.907, 1.847),
    (28.938535, 0.5, None),
    (INF, 0.15, 1.517),
    (INF, 0.5, None),  # 15
    (INF, 0.3, 1.517),
    (INF, 0.746, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456763B2/example-6")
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
