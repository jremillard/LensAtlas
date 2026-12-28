"""US12210216B2/embodiment-6: wide-angle lens, 7 elements, 2.384 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 5000.0
STOP = 7
EPD = 2.384 / 1.6
HALF_FIELD = 77.6167

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.55422941, 1.172, (1.834, 37.21)),  # 1
    (3.360056171, 3.082, None),
    (8.705154833, 0.7, (1.589, 61.25)),
    (3.059597338, 0.734, None),
    (9.458202749, 2.937, (1.946, 17.94)),  # 5
    (7.062189369, 0.191, None),
    (INF, 0.316, None),  # 7: stop
    (23.81266487, 4.5, (1.835, 42.73)),
    (-6.098752929, 0.05, None),
    (10.5464003, 3.507, (1.593, 68.34)),  # 10
    (-9.222668627, 0.05, None),
    (11.0918242, 2.678, (1.593, 68.34)),
    (-4.9903299, 0.001, None),
    (-4.9903299, 0.765, (1.946, 17.94)),
    (-41.58427497, 0.117, None),  # 15
    (INF, 0.55, (1.516, 64.16)),
    (INF, 2.65, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210216B2/embodiment-6")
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
