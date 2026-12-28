"""US12663616B2/embodiment-4: camera lens, 6 elements, 5.018 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.018 / 1.83
HALF_FIELD = 40.905

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -11.615, None),  # 1: stop
    (-86.511, 1.0, (1.5168, 64.21)),
    (4.77, 4.844, None),
    (13.663, 5.93, (1.8467, 23.79)),
    (-16.831, 0.03, None),  # 5
    (5.222, 1.828, (1.618, 63.41)),
    (-6.494, 0.0, None),
    (-6.631, 0.6, (1.8467, 23.79)),
    (5.258, 0.452, None),
    (-30.7, 2.605, (1.804, 46.57)),  # 10
    (-6.835, 0.1, None),
    (7.267, 3.303, (1.804, 46.57)),
    (9.044, 0.644, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 2.747, None),  # 15
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.051, None),
]

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12663616B2/embodiment-4")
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
