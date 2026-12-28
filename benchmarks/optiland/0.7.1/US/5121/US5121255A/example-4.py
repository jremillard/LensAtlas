"""US5121255A/example-4: microscope objective, 4 elements, 30 mm, NA 0.083. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 4.9797

ROWS = [  # radius, thickness, index
    (9.253, 6.0, 1.454404),  # 1
    (-7.288, 0.45, None),
    (-6.328, 1.0, 1.488346),
    (12.992, 17.75, None),
    (11.98, 5.0, 1.454404),  # 5
    (-6.062, 0.1, None),
    (-6.062, 3.0, 1.488346),
    (-49.692, 9.30178, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5121255A/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
