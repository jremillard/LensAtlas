"""US4146304A/embodiment-1: microscope objective, 5 elements, 1 mm, NA 0.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.26

ROWS = [  # radius, thickness, index
    (0.9174, 0.0526, 1.51728),  # 1
    (10.7743, 0.0035, None),
    (0.4608, 0.0817, 1.4925),
    (-0.6727, 0.0869, 1.62588),
    (0.7925, 0.3404, None),  # 5
    (1.1821, 0.1291, 1.834),
    (-0.8103, 0.1183, None),
    (-0.3159, 0.0351, 1.48749),
    (0.6871, 0.5114, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4146304A/embodiment-1")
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
