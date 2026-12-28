"""US12210216B2/embodiment-4: wide-angle lens, 7 elements, 2.425 mm, f/1.64. Optiland 0.7.1.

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
EPD = 2.425 / 1.64
HALF_FIELD = 76.5404

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.981269982, 1.474, (1.834, 37.21)),  # 1
    (3.432697884, 2.803, None),
    (9.23621204, 0.7, (1.589, 61.25)),
    (3.161130064, 1.551, None),
    (8.169233822, 2.553, (1.946, 17.94)),  # 5
    (6.28547869, 0.268, None),
    (INF, 0.359, None),  # 7: stop
    (21.89798428, 3.69, (1.835, 42.73)),
    (-6.402630433, 0.848, None),
    (12.44445741, 2.981, (1.593, 68.34)),  # 10
    (-8.77426293, 0.082, None),
    (10.39872536, 2.196, (1.593, 68.34)),
    (-5.521500934, 0.001, None),
    (-5.521500934, 0.7, (1.946, 17.94)),
    (-33.87179944, 0.442, None),  # 15
    (INF, 0.55, (1.516, 64.16)),
    (INF, 2.803, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210216B2/embodiment-4")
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
