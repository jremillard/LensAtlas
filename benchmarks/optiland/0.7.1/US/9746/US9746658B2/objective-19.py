"""US9746658B2/objective-19: microscope objective, 25 elements, 9 mm, NA 1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 24.3

ROWS = [  # radius, thickness, index
    (79.2452, 4.197, 1.88306),  # 1
    (-422.1492, 0.1, None),
    (24.7643, 2.638, 1.63779),
    (29.1246, 0.1, None),
    (24.2264, 4.143, 1.73806),  # 5
    (37.4278, 1.009, 1.88306),
    (20.4267, 4.395, None),
    (78.6093, 0.9, 1.75504),
    (26.3219, 4.508, None),
    (-81.0144, 0.8, 1.61803),  # 10
    (58.6989, 42.292, None),
    (55.0586, 2.117, 1.73806),
    (151.4859, 0.9, 1.49702),
    (34.4437, 9.956, None),
    (-19.076, 5.226, 1.73806),  # 15
    (-87.4837, 8.957, 1.49702),
    (-41.3866, 0.853, None),
    (-138.8114, 20.983, 1.43876),
    (-29.7904, 4.191, 1.63779),
    (-37.3445, 0.1, None),  # 20
    (-334.4963, 14.643, 1.43876),
    (-40.669, 2.0, 1.75504),
    (-85.8487, 0.1, None),
    (150.7597, 22.221, 1.43876),
    (-49.4844, 2.3, 1.75504),  # 25
    (-184.2894, 4.59, 1.84676),
    (-103.753, 0.1, None),
    (78.5986, 23.795, 1.43876),
    (-88.0169, 5.662, 1.63779),
    (74.6831, 20.692, 1.43876),  # 30
    (-111.3362, 0.1, None),
    (1334.3709, 3.119, 1.5691),
    (-461.9394, 0.1, None),
    (61.8679, 10.855, 1.5691),
    (230.6251, 0.1, None),  # 35
    (29.8313, 24.581, 1.5691),
    (40.4034, 0.696, None),
    (16.1427, 13.764, 1.88306),
    (6.7369, 1.549, 1.51635),
    (INF, 0.5, 1.51486),  # 40
    (INF, 0.17, 1.52347),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9746658B2/objective-19")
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
