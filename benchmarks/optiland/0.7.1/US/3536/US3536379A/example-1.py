"""US3536379A/example-1: camera lens, 3 elements, 1 mm, f/5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1 / 5.9

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (0.51416, 0.012, (1.67245, 45.8)),  # 1: stop
    (0.320041, 0.025, (1.54408, 73)),
    (-0.320041, 0.012, (1.57125, 55.8)),
    (-3.37378, 0.9775, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3536379A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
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
