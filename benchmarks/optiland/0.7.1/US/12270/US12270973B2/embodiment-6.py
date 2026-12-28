"""US12270973B2/embodiment-6: wide-angle lens, 7 elements, 3.267 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 5000.0
STOP = 5
EPD = 3.267 / 1.64
HALF_FIELD = 56.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.381908264, 1.0, (1.755, 52.32)),  # 1
    (2.662464749, 1.865, None),
    (14.49338316, 2.73, (1.946, 17.94)),
    (10.42373821, 0.16, None),
    (INF, 0.12, None),  # 5: stop
    (-17.19380106, 5.0, (1.593, 68.34)),
    (-5.192790123, 0.06, None),
    (11.30761047, 1.875, (1.835, 42.73)),
    (-50.8865342, 1.744, None),
    (10.93106985, 1.0, (1.946, 17.94)),  # 10
    (4.599181732, 0.001, None),
    (4.599181732, 2.713, (1.593, 68.34)),
    (50.0, 0.05, None),
    (10.35581591, 2.014, (1.835, 42.73)),
    (37.55066215, 0.232, None),  # 15
    (INF, 0.55, (1.517, 64.17)),
    (INF, 2.45, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12270973B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
