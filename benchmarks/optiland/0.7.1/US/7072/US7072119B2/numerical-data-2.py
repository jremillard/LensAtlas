"""US7072119B2/numerical-data-2: microscope zoom lens, 15 elements, 54 to 648 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d10, d13, d18
    1: (2.7, 0.4, 36.291, 17.386, 0.282),
    2: (18.065, 26.062, 4.634, 11.982, 11.38),
    3: (32.396, 29.523, 0.999, 3.57, 20.267),
}


def rows(d5, d10, d13, d18):
    """Radius, thickness, index."""
    return [
        (78.1429, 3.986, 1.497),  # 1
        (-50.641, 2.0, 1.71736),
        (-177.066, 0.25, None),
        (45.3027, 2.5638, 1.56907),
        (INF, d5, None),  # 5
        (46.1166, 2.7744, 1.7847),
        (-23.4179, 1.5103, 1.741),
        (21.0177, 1.8346, None),
        (-31.1044, 1.8, 1.755),
        (43.9016, d10, None),  # 10
        (-23.4911, 1.8, 1.7725),
        (2180.678, 2.0345, None),
        (INF, d13, None),
        (224.1202, 2.1284, 1.56907),
        (-35.8633, 0.2, None),  # 15
        (44.0038, 1.5835, 1.834),
        (22.9718, 3.4756, 1.497),
        (-48.68, d18, None),
        (-78.5752, 1.6, 1.76182),
        (-46.7222, 1.6, 1.72916),  # 20
        (2058.414, 30.0, None),
        (37.966, 3.0, 1.51742),
        (134.562, 2.08, None),
        (31.192, 3.5, 1.48749),
        (340.249, 2.0, 1.58267),  # 25
        (24.76, 22.0, None),
        (INF, 100.0, 1.51633),
        (INF, 0.0, None),
        (INF, 65.0, 1.56883),
        (INF, 53.2061, None),  # 30
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7072119B2/numerical-data-2")
    lens.surfaces.add(index=0, thickness=INF)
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


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
