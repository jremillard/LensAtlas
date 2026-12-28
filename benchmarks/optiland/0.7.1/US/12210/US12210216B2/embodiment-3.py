"""US12210216B2/embodiment-3: wide-angle lens, 7 elements, 2.428 mm, f/1.64. Optiland 0.7.1.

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
EPD = 2.428 / 1.64
HALF_FIELD = 76.3905

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.02891786, 1.537, (1.834, 37.21)),  # 1
    (3.405466722, 2.574, None),
    (10.05507463, 0.7, (1.589, 61.25)),
    (3.273668219, 1.817, None),
    (7.874553071, 2.553, (1.946, 17.94)),  # 5
    (6.011209858, 0.35, None),
    (INF, 0.297, None),  # 7: stop
    (18.51272287, 3.532, (1.835, 42.73)),
    (-6.778274784, 1.014, None),
    (13.50183513, 2.694, (1.593, 68.34)),  # 10
    (-8.695084221, 0.089, None),
    (10.01989308, 2.296, (1.593, 68.34)),
    (-5.526081598, 0.001, None),
    (-5.526081598, 0.7, (1.946, 17.94)),
    (-29.49173625, 0.468, None),  # 15
    (INF, 0.55, (1.516, 64.16)),
    (INF, 2.828, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210216B2/embodiment-3")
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
