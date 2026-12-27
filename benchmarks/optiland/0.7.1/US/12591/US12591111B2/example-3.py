"""US12591111B2/example-3: nine-element camera lens with conic surfaces. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
FOCAL = 6.85

A = (1.546, 56)
B = (1.677, 19.2)
C = (1.667, 20.4)
E = (1.57, 37.4)
FILTER = (1.518, 64.2)

ROWS = [  # radius, thickness, glass, k
    (2.738, 0.906, A, 0),
    (12.118, 0.067, None, 0),
    (11.796, 0.293, A, 0),
    (15.276, 0.062, None, 0),
    (9.511, 0.242, B, 0),
    (4.756, 0.466, None, 0),
    (-80, 0.318, A, -94.9333),
    (-82.565, 0.272, None, 94.9207),
    (33.797, 0.377, C, 25.1367),
    (16.284, 0.584, None, -10.4559),
    (9.85, 0.495, E, -28.0517),
    (13.607, 0.541, None, -90.426),
    (3.649, 0.429, A, -4.484),
    (15.376, 0.091, None, -4.484),
    (17, 0.401, E, -43.8087),
    (16.398, 0.764, None, 11.8383),
    (6.093, 0.493, A, -84.4472),
    (2.024, 0.37, None, -7.0202),
    (INF, 0.11, FILTER, 0),
    (INF, 0.8, None, 0),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, epd):
    lens = Optic("US12591111B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, conic) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            conic=conic,
            is_stop=i == 1,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, FOCAL / 4).paraxial.f2())}  # F/4: no F-number given
for number in range(1, 10):
    first = 2 * number - 2  # position in ROWS
    element = build(ROWS[first : first + 2], 0.1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))
