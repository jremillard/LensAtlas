"""US9581791B1/embodiment-7: wide-angle lens, 6 elements, 4.156 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.156 / 2.8
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.49320912, 2.0, (1.835, 42.7)),  # 1
    (4.69436922, 6.547, None),
    (7.72680755, 0.5, (1.555, 58.91)),
    (4.108930752, 0.494, None),
    (7.229317316, 4.0, (1.847, 23.8)),  # 5
    (7.366242642, 0.374, None),
    (INF, 0.1, None),  # 7: stop
    (6.914164968, 3.713, (1.835, 42.7)),
    (-7.151532421, 0.36, None),
    (16.30982058, 2.488, (1.609, 53.53)),  # 10
    (-3.202837951, 3.784, (1.847, 23.8)),
    (-101.2926313, 0.129, None),
    (INF, 1.5, (1.517, 64.13)),
    (INF, 4.01, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 5: 10, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581791B1/embodiment-7")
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
