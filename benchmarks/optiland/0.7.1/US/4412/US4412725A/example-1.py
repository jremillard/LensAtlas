"""US4412725A/example-1: zoom lens, 8 elements, 20.6 to 38.6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d6, d16
    1: (20.6, 2.8, 31.27, 23.2228),
    2: (28, 2.8, 14.16, 27.3675),
    3: (38.6, 2.8, 1.08, 33.3053),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (40.7, 1.53, (1.8061, 40.9)),  # 1
        (23.37, 9.1, None),
        (-54.49, 1.36, (1.618, 63.4)),
        (425, 0.1, None),
        (60.078, 2.43, (1.80518, 25.4)),  # 5
        (126.23, d6, None),
        (75.21, 2.98, (1.7725, 49.6)),
        (-122, 0.1, None),
        (19.175, 4.26, (1.72916, 54.7)),
        (50.501, 0.1, None),  # 10
        (22.534, 2.53, (1.618, 63.4)),
        (37.05, 2.53, None),
        (-100.246, 2.56, (1.80518, 25.4)),
        (15.6, 4.19, None),
        (68, 2.54, (1.8061, 40.9)),  # 15
        (-29.3, d16, None),  # 16: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US4412725A/example-1")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
