"""US7072119B2/numerical-data-4: microscope zoom lens, 15 elements, 54 to 864 mm. Optiland 0.7.1.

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
    1: (2.6999, 0.368, 29.982, 29.478, 9.218),
    2: (17.999, 27.168, 3.182, 27.569, 11.126),
    3: (43.18, 29.776, 0.574, -0.255, 38.951),
}


def rows(d5, d10, d13, d18):
    """Radius, thickness, index."""
    return [
        (51.4154, 4.0083, 1.43875),  # 1
        (-46.1254, 2.0, 1.68893),
        (-139.727, 0.25, None),
        (52.2809, 2.1703, 1.603),
        (INF, d5, None),  # 5
        (63.3929, 3.5049, 1.7847),
        (-19.3362, 1.5103, 1.741),
        (16.1879, 1.3419, None),
        (-18.7999, 1.8, 1.755),
        (95.7422, d10, None),  # 10
        (-213.202, 1.8, 1.834),
        (INF, 1.0, None),
        (INF, d13, None),
        (277.7207, 1.8148, 1.56907),
        (-60.8805, 0.2, None),  # 15
        (71.4519, 0.968, 1.834),
        (38.4312, 2.686, 1.43875),
        (-65.9166, d18, None),
        (-123.656, 1.5, 1.76182),
        (-73.6322, 1.4, 1.741),  # 20
        (2395.896, 30.0, None),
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
    lens = Optic("US7072119B2/numerical-data-4")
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
