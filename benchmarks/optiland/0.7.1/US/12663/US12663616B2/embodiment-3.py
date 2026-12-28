"""US12663616B2/embodiment-3: camera lens, 6 elements, 9.709 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.709 / 1.83
HALF_FIELD = 20.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -6.749, None),  # 1: stop
    (38.447, 0.5, (1.5168, 64.21)),
    (5.578, 3.909, None),
    (8.598, 1.405, (1.8467, 23.79)),
    (-47.685, 0.05, None),  # 5
    (7.025, 2.601, (1.497, 81.59)),
    (-12.31, 0.0, None),
    (-12.31, 0.721, (2.0017, 20.71)),
    (6.357, 1.926, None),
    (-21.84, 0.95, (1.804, 46.57)),  # 10
    (-6.705, 3.065, None),
    (8.684, 4.186, (1.804, 46.57)),
    (12.195, 1.304, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 3.069, None),  # 15
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.179, None),
]

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12663616B2/embodiment-3")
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
