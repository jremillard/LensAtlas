"""US7072119B2/numerical-data-3: microscope zoom lens, 15 elements, 45 to 1250 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d10, d12, d13, d18
    1: (2.2498, 0.392, 26.206, 15.901, 25.007, 1.187),
    2: (17.999, 33.819, 2.041, 6.638, 23.71, 2.484),
    3: (62.467, 36.692, 4.789, 1.018, 0.925, 25.269),
}


def rows(d5, d10, d12, d13, d18):
    """Radius, thickness, index."""
    return [
        (80.2951, 3.7959, 1.497),  # 1
        (-55.7625, 2.6, 1.72825),
        (-185.593, 0.25, None),
        (55.2449, 2.5513, 1.56907),
        (INF, d5, None),  # 5
        (34.9024, 3.2865, 1.7847),
        (-26.0188, 1.4898, 1.741),
        (21.4048, 1.7059, None),
        (-37.9087, 1.7856, 1.741),
        (24.7416, d10, None),  # 10
        (-24.9718, 1.8, 1.741),
        (631.4463, d12, None),
        (INF, d13, None),
        (78.5147, 2.6378, 1.56907),
        (-44.4687, 0.2, None),  # 15
        (32.7895, 1.65, 1.834),
        (18.486, 4.0922, 1.497),
        (-42.954, d18, None),
        (-44.0524, 1.8628, 1.7552),
        (-24.3713, 1.6, 1.741),  # 20
        (89.3433, 30.0, None),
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
    lens = Optic("US7072119B2/numerical-data-3")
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
