"""US7085064B2/data-4: wide-angle lens, 4 elements, 1 mm, f/5.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 9.3606
STOP = 8
EPD = 1 / 5.02
HALF_FIELD = 58.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.208, (1.7682, 71.79)),  # 1
    (0.7696, 0.3432, None),
    (INF, 0.1352, None),
    (INF, 0.416, (1.52287, 59.89)),
    (INF, 0.0416, None),  # 5
    (1.765, 0.7072, (1.84666, 23.78)),
    (INF, 0.104, None),
    (INF, 0.0312, None),  # 8: stop
    (INF, 0.5512, (1.72916, 54.68)),
    (-1.324, 0.0208, None),  # 10
    (INF, 0.0312, None),
    (INF, 1.0401, (1.494, 75)),
    (INF, 0.624, None),
    (INF, 0.0312, None),
    (6.3007, 0.7072, (1.883, 40.76)),  # 15
    (INF, 0.0104, (1.56384, 60.7)),
    (INF, 0.416, (1.511, 64.14)),
    (INF, 0.0088, (1.56384, 60.7)),
    (INF, 0.0, None),
    (INF, -0.035197, None),  # 20
]

ELEMENTS = {1: 1, 2: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7085064B2/data-4")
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
