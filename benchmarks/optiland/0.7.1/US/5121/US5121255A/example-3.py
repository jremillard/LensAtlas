"""US5121255A/example-3: microscope objective, 4 elements, 30 mm, NA 0.083. Optiland 0.7.1.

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
    (7.6, 3.6, 1.454404),  # 1
    (-5.7, 0.2, None),
    (-5.3, 0.9, 1.488346),
    (17.55, 20.5, None),
    (7.26, 1.0, 1.488346),  # 5
    (-22.8, 0.1, None),
    (-5.2, 3.5, 1.488346),
    (-17.43, 2.58564, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5121255A/example-3")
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
