"""US12517323B2/table-1: camera lens, 6 elements, 4.007 mm, f/1.822. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.007 / 1.822
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.0174, 0.675, (1.544, 56.1)),  # 1
    (13.2776, 0.085, None),
    (2.8176, 0.23, (1.661, 20.38)),
    (1.9728, 0.4191, None),
    (11.4887, 0.675, (1.544, 56.1)),  # 5: stop
    (-5.4893, 0.3015, None),
    (-1.1885, 0.34, (1.615, 25.96)),
    (-1.6206, 0.03, None),
    (2.9156, 0.5536, (1.544, 56.1)),
    (3.4481, 0.2336, None),  # 10
    (1.278, 0.4817, (1.534, 56.19)),
    (1.0558, 0.2881, None),
    (INF, 0.21, (1.523, 65.4)),
    (INF, 0.7, None),
    (INF, 0.02, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12517323B2/table-1")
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
