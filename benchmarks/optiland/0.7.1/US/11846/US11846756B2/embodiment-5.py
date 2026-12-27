"""US11846756B2/embodiment-5: six-element camera lens with conic surfaces. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

ROWS = [  # radius, thickness, glass, conic
    (INF, 0.04, None, 0),
    (1.9326, 0.495, (1.55, 51.1), -0.6309),
    (-120, 0.0723, None, 99),
    (-20.5603, 0.3794, (1.55, 55.5), -61.307),
    (-7.2664, 0.03, None, -13.8306),
    (10.8835, 0.25, (1.66, 20.4), 95.1124),
    (3.17, 0.2907, None, 5.83),
    (20.1885, 0.4285, (1.61, 28.4), -44.1994),
    (6.4794, 0.3024, None, 12.144),
    (2.3184, 0.5359, (1.56, 42.7), -12.4999),
    (-3.7098, 0.4174, None, -16.8121),
    (-5.6196, 0.3138, (1.54, 56.1), 3.5215),
    (1.6791, 0.1579, None, -10.4313),
    (INF, 0.11, (1.52, 64.2), 0),
    (INF, 0.6, None, 0),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd):
    lens = Optic("US11846756B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, conic) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            conic=conic,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 1, 3.48 / 4).paraxial.f2())}
for number in range(1, 7):
    first = 2 * number - 1  # position in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))
