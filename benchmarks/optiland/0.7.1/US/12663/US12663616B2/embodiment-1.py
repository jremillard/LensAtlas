"""US12663616B2/embodiment-1: camera lens, 6 elements, 5.461 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.461 / 1.83
HALF_FIELD = 37.655

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -7.259, None),  # 1: stop
    (-31.323, 1.0, (1.5168, 64.21)),
    (4.485, 2.885, None),
    (10.784, 3.151, (1.8467, 23.79)),
    (-23.02, 0.1, None),  # 5
    (5.303, 2.053, (1.618, 63.41)),
    (-6.181, 0.0, None),
    (-6.181, 0.6, (1.8467, 23.79)),
    (5.342, 0.61, None),
    (-14.512, 1.703, (1.804, 46.57)),  # 10
    (-5.28, 0.1, None),
    (6.883, 2.84, (1.804, 46.57)),
    (11.846, 0.938, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 3.042, None),  # 15
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.13, None),
]

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12663616B2/embodiment-1")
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
