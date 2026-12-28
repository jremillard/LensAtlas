"""US12287459B2/embodiment-3: seven-element wide-angle lens, object at 5 m. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
OBJECT = 5000.0
EPD = 3.155 / 1.64
HALF_FIELD = 56.0

L1 = (1.755, 52.32)
L2 = L5 = (1.946, 17.94)
L3 = L6 = (1.593, 68.34)
L4 = L7 = (1.835, 42.73)

ROWS = [  # radius, thickness, glass
    (8.524008484, 1.013, L1),
    (2.571020153, 2.362, None),
    (8.978686838, 1.0, L2),
    (6.145629393, 0.219, None),
    (INF, 0.104, None),
    (-19.61687006, 4.964, L3),
    (-5.319766826, 0.12, None),
    (16.21585425, 3.876, L4),
    (-14.60378116, 1.594, None),
    (11.36053902, 1.001, L5),  # cemented to the next element
    (4.371465224, 2.846, L6),
    (50.0, 0.05, None),
    (9.627529247, 1.61, L7),
    (36.33531784, 0.242, None),
    (INF, 0.55, (1.517, 64.17)),
    (INF, 2.453, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, distance=INF, angle=0.0):
    lens = Optic("US12287459B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 5, EPD, OBJECT, HALF_FIELD).paraxial.f2())}
for number, first in enumerate((0, 2, 5, 7, 9, 10, 12), start=1):  # position in ROWS
    (front, thickness, glass), (back, *_) = ROWS[first : first + 2]
    element = build([(front, thickness, glass), (back, 0.0, None)], 1, 0.1)  # alone in air
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))
