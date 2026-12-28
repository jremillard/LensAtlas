"""US7486445B2/embodiment-5: microscope objective, 14 elements, 3 mm, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.8

ROWS = [  # radius, thickness, index
    (7.2498, 2.4061, 1.738),  # 1
    (35.9211, 1.8956, None),
    (-40.4882, 0.8, 1.5163),
    (3.7952, 2.5, None),
    (-6.4981, 4.4761, 1.63797),  # 5
    (11.0412, 4.6101, 1.60298),
    (-7.1623, 0.829, None),
    (-8.8271, 1.0, 1.63797),
    (9.9845, 4.5169, 1.43873),
    (-13.6626, 0.2, None),  # 10
    (19.5522, 4.851, 1.43873),
    (-9.1275, 1.0, 1.63797),
    (-33.2939, 0.882, None),
    (11.6369, 3.7073, 1.43873),
    (-132.5259, 1.0, 1.63797),  # 15
    (7.9276, 5.9486, 1.49692),
    (-26.7434, 0.2, None),
    (8.8442, 3.2272, 1.60298),
    (62.3111, 0.12, None),
    (3.6502, 4.2001, 1.88298),  # 20
    (1.6496, 0.5, 1.45852),
    (INF, 0.32, 1.4043),
    (INF, 0.17, 1.52426),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7486445B2/embodiment-5")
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
