"""US7158310B2/embodiment-6: microscope objective, 13 elements, 4.5 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.1

ROWS = [  # radius, thickness, index
    (6.2338, 2.15, 1.738),  # 1
    (8.909, 2.5333, None),
    (INF, 1.0, 1.61336),
    (4.5365, 2.5, None),
    (-6.6201, 1.0, 1.48749),  # 5
    (7.6651, 3.2789, 1.497),
    (-13.1997, 0.2546, None),
    (265.4354, 2.5874, 1.43875),
    (-8.8689, 1.5, 1.61336),
    (-15.3649, 0.445, None),  # 10
    (53.324, 1.3013, 1.43875),
    (-43.4784, 0.3034, None),
    (11.3411, 4.9932, 1.43875),
    (-9.0817, 1.65, 1.61336),
    (INF, 0.7549, None),  # 15
    (8.696, 4.9892, 1.43875),
    (-9.5704, 1.5, 1.61336),
    (-98.6582, 1.45, None),
    (14.6149, 1.7643, 1.43875),
    (-19.0258, 0.144, None),  # 20
    (3.0554, 3.3998, 1.755),
    (2.4258, 0.4, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7158310B2/embodiment-6")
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
