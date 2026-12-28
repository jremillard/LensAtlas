"""US4770509A/embodiment-4: zoom lens, 8 elements, 36 to 68 mm, f/3.3 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d15
    1: (36, 3.3, 23.536, 45.4462),
    2: (50, None, 9.925, 55.2453),
    3: (68, 4.6, 0.66, 67.8444),
}


def rows(d6, d15):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (33.177, 1.7, (1.72, 50.28)),  # 1
        (16.693, 7.4, None),
        (-113.68, 1.2, (1.72, 50.28)),
        (49.947, 0.4, None),
        (28.363, 3.6, (1.75692, 31.7)),  # 5
        (130.697, d6, None),
        (60.918, 2.5, (1.62041, 60.29)),
        (-66.782, 0.1, None),
        (18.801, 4.1, (1.6516, 58.54)),
        (-174.777, 1.1, (1.65128, 38.2)),  # 10
        (45.733, 1.55, None),
        (INF, 1.55, None),  # 12: stop
        (-70.642, 2.8, (1.72825, 28.34)),
        (19.17, 2.4, None),
        (90.708, 2.6, (1.62004, 36.35)),  # 15
        (-26.355, d15, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US4770509A/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
