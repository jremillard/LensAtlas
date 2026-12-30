"""Camera lens, 6 elements, 28.919 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (17.8764, 0.81, 1.688931),  # 1
    (10.9986, 2.5, 1.882997),
    (52.4303, 2.5, None),
    (INF, 4.0, None),
    (-12.8644, 1.2, 1.92286),  # 5
    (18.68, 4.56, 1.903658),
    (-11.4424, 3.6, None),
    (-8.2051, 1.0, 1.622992),
    (-22.7057, 1.07, None),
    (39.1563, 3.8, 1.903658),  # 10
    (-180.3179, 2.5, None),
    (INF, 2.8, 1.55),
    (INF, 7.323728, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9075222B2/example-2")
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
