"""US11899171B2/table-9: wide-angle lens, 7 elements, 3.346 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.346 / 2.04
HALF_FIELD = 50.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.223, 0.433, (1.546, 56.095)),  # 1
    (-2.885, 0.041, None),
    (1.752, 0.238, (1.619, 25.96)),
    (1.505, 0.349, None),
    (15.354, 0.919, (1.546, 56.095)),  # 5: stop
    (-2.227, 0.262, None),
    (-2.98, 0.253, (1.678, 19.246)),
    (-7.004, 0.341, None),
    (-1.663, 0.363, (1.57, 37.357)),
    (-3.91, 0.03, None),  # 10
    (1.291, 0.576, (1.546, 56.095)),
    (-22.198, 0.438, None),
    (1.536, 0.23, (1.546, 56.095)),
    (0.798, 0.345, None),
    (INF, 0.21, (1.518, 64.197)),  # 15
    (INF, 0.656, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11899171B2/table-9")
    lens.surfaces.add(index=0, thickness=INF)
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
