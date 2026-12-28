"""US4568150A/embodiment-4: zoom lens, 14 elements, 66.923 to 194.149 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d12, d15, d26
    1: (66.923, None, 2.128, 36.355, 10.982, 43.6564),
    2: (113.941, None, 24.404, 23.26, 1.8, 43.6575),
    3: (194.149, None, 37.471, 0.976, 11.017, 43.6581),
}


def rows(d5, d12, d15, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (125.0059, 2.6, (1.78472, 25.68)),  # 1
        (58.416, 6.8, (1.62299, 58.14)),
        (INF, 0.15, None),
        (88.051, 4.6, (1.62299, 58.14)),
        (INF, d5, None),  # 5
        (-212.454, 1.7, (1.7432, 49.31)),
        (24.101, 3.4, (1.78472, 25.68)),
        (35.649, 4.0, None),
        (-53.172, 1.6, (1.7725, 49.66)),
        (95.653, 0.64, None),  # 10
        (68.31, 3.2, (1.78472, 25.68)),
        (-233.9318, d12, None),
        (117.339, 5.8, (1.51112, 60.48)),
        (-30.722, 2.0, (1.78472, 25.68)),
        (-52.837, d15, None),  # 15
        (INF, 1.7, None),  # 16: stop
        (26.4827, 5.6, (1.50048, 65.99)),
        (INF, 2.2, None),
        (-128.0029, 2.0, (1.8061, 40.95)),
        (199.5243, 19.9834, None),  # 20
        (100.7291, 3.6, (1.51742, 52.41)),
        (-63.4132, 10.9209, None),
        (-19.6359, 1.8, (1.7725, 49.66)),
        (-81.8964, 8.5646, None),
        (113.1923, 4.0, (1.51112, 60.48)),  # 25
        (-132.6134, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US4568150A/embodiment-4")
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
