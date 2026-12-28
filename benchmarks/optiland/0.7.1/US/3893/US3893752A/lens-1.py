"""US3893752A/lens-1: microscope objective, 5 elements, 1 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.3

ROWS = [  # radius, thickness, index
    (2.587, 0.384, 1.4978),  # 1
    (-1.318, 0.186, 1.8061),
    (-4.399, 0.66, None),
    (2.151, 0.391, 1.4866),
    (-1.349, 0.186, 1.7847),  # 5
    (-2.564, 0.023, None),
    (0.926, 0.949, 1.7865),
    (4.498, 0.168, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3893752A/lens-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
