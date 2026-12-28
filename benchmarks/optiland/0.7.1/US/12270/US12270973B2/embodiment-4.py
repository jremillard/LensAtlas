"""US12270973B2/embodiment-4: wide-angle lens, 7 elements, 3.369 mm, f/1.64. Optiland 0.7.1.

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
EPD = 3.369 / 1.64
HALF_FIELD = 56.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.13726392, 1.0, (1.755, 52.32)),  # 1
    (2.778329129, 1.769, None),
    (10.83042628, 2.73, (1.946, 17.94)),
    (9.333586527, 0.185, None),
    (INF, 0.13, None),  # 5: stop
    (-81.24010171, 5.0, (1.593, 68.34)),
    (-5.553178922, 0.06, None),
    (14.38931727, 2.077, (1.835, 42.73)),
    (-22.0791214, 1.049, None),
    (11.24981742, 1.144, (1.946, 17.94)),  # 10
    (4.786488409, 0.001, None),
    (4.786488409, 2.624, (1.593, 68.34)),
    (50.0, 0.05, None),
    (11.24043879, 2.033, (1.835, 42.73)),
    (20.92902617, 0.348, None),  # 15
    (INF, 0.55, (1.517, 64.17)),
    (INF, 2.45, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12270973B2/embodiment-4")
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
