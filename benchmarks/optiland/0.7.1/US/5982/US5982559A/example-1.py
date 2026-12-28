"""US5982559A/example-1: microscope objective, 16 elements, 4.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.0994, 1.7, (1.58, 40.76)),  # 1: stop
    (20.7999, 0.1, None),
    (12.0994, 3.75, (1.55, 45.87)),
    (128.035, 6.1, (1.77, 50.22)),
    (5.4879, 3.05, None),  # 5
    (-5.2034, 7.1, (1.53, 51.35)),
    (-1999.5, 4.85, (1.5, 82.52)),
    (-9.5077, 0.1, None),
    (-25.286, 1.1, (1.5, 56.41)),
    (43.693, 6.45, (1.43, 95.25)),  # 10
    (-9.5626, 1.85, (1.71, 53.93)),
    (-17.3355, 0.05, None),
    (20.3123, 7.05, (1.43, 92.25)),
    (-15.0998, 1.3, (1.61, 44.41)),
    (-68.852, 0.1, None),  # 15
    (13.3198, 7.3, (1.43, 95.25)),
    (-22.1996, 1.1, (1.55, 45.87)),
    (30.77, 0.1, None),
    (12.0508, 3.4, (1.5, 82.52)),
    (47.078, 0.1, None),  # 20
    (6.1507, 3.35, (1.5, 82.52)),
    (9.9147, 0.1, None),
    (3.5214, 3.35, (1.77, 50.22)),
    (1.0508, 0.65, (1.52, 58.9)),
    (INF, 0.2814, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5982559A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
