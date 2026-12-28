"""US4166674A/embodiment-2: microscope objective, 6 elements, 1 mm, NA 0.13. Optiland 0.7.1.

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
    (0.5686, 0.1098, 1.62041),  # 1
    (-6.5466, 0.0146, None),
    (0.2796, 0.0797, 1.497),
    (-0.8967, 0.2283, 1.5927),
    (0.1362, 0.1771, None),  # 5
    (-0.1352, 0.0371, 1.7352),
    (-0.7694, 0.0911, 1.755),
    (-0.2095, 0.0238, None),
    (0.6766, 0.0713, 1.795),
    (-0.9961, 0.3603, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4166674A/embodiment-2")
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
