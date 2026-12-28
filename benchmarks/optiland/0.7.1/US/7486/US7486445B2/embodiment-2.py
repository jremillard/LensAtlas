"""US7486445B2/embodiment-2: microscope objective, 14 elements, 3 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.4

ROWS = [  # radius, thickness, index
    (8.8041, 2.9073, 1.8),  # 1
    (18.8036, 4.2261, None),
    (INF, 0.8, 1.48745),
    (3.5269, 2.4, None),
    (-4.0409, 1.7678, 1.63797),  # 5
    (9.0871, 4.6876, 1.60298),
    (-6.7126, 0.1996, None),
    (-30.3754, 1.0, 1.63797),
    (13.4308, 3.4902, 1.43873),
    (-13.0273, 0.2, None),  # 10
    (29.3071, 3.9412, 1.43873),
    (-9.2538, 1.0, 1.63797),
    (-58.7464, 0.2004, None),
    (13.7643, 4.1918, 1.43873),
    (-18.1665, 1.0, 1.61336),  # 15
    (8.5793, 6.8055, 1.49692),
    (-16.9794, 0.1983, None),
    (8.4959, 4.716, 1.49692),
    (-77.8515, 0.12, None),
    (3.2544, 3.8164, 1.88298),  # 20
    (1.3252, 0.53, 1.5163),
    (INF, 0.16, 1.51483),
    (INF, 0.17, 1.52426),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7486445B2/embodiment-2")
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
