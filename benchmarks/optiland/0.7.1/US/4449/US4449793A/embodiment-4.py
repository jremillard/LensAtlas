"""Camera lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (224.63, 15.5, 1.5182),  # 1
    (782.58, 0.41, None),
    (102.1, 9.96, 1.618),
    (54.75, 25.27, None),
    (103.88, 10.13, 1.618),  # 5
    (56.27, 18.61, None),
    (-512.0, 49.07, 1.8052),
    (-242.66, 8.0, None),
    (213.26, 13.39, 1.8052),
    (12908.22, 10.0, None),  # 10
    (-11793.84, 23.43, 1.7725),
    (-121.53, 1.02, None),
    (-172.62, 9.52, 1.8052),
    (160.26, 9.5, None),
    (-206.98, 4.5, 1.8052),  # 15
    (1369.49, 12.5, 1.7425),
    (-120.26, 10.0, None),
    (-375.5, 12.5, 1.6968),
    (-159.81, 0.6, None),
    (891.3, 17.0, 1.6968),  # 20
    (-197.77, 150.945411, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4449793A/embodiment-4")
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
