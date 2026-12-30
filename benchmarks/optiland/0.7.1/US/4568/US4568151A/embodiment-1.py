"""Camera lens, 5 elements, 10 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.5  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.0633, 0.7537, 1.83481),  # 1
    (7.2612, 0.3624, None),
    (-12.7939, 0.2899, 1.78472),
    (2.3634, 0.8117, 1.5927),
    (9.6117, 0.3104, None),  # 5
    (INF, 0.1839, None),
    (5.7283, 0.7247, 1.62588),
    (-5.9487, 1.8223, None),
    (-2.3029, 0.2899, 1.7725),
    (-4.3465, 4.249237, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4568151A/embodiment-1")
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
