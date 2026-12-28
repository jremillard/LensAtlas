"""US9581791B1/embodiment-6: wide-angle lens, 6 elements, 3.781 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.781 / 2
HALF_FIELD = 70.001

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.71018026, 2.091, (1.833, 42.77)),  # 1
    (4.696281858, 7.479, None),
    (7.184392586, 0.5, (1.556, 54.23)),
    (4.073260152, 0.778, None),
    (7.459085455, 4.0, (1.847, 23.8)),  # 5
    (9.712976733, 0.424, None),
    (INF, 0.1, None),  # 7: stop
    (8.792717395, 3.223, (1.66, 49.91)),
    (-6.169926191, 0.1, None),
    (11.64308311, 2.652, (1.605, 53.87)),  # 10
    (-3.926490864, 1.491, (1.847, 23.8)),
    (-146.0787985, 0.102, None),
    (INF, 1.5, (1.517, 64.13)),
    (INF, 5.387, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581791B1/embodiment-6")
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
