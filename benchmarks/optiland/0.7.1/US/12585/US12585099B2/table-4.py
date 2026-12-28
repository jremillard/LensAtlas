"""US12585099B2/table-4: microscope objective, 12 elements, 4.739 mm, f/1.075. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.739 / 1.075
HALF_FIELD = 3.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -45.156, None),  # 1: stop
    (-30.946, 1.067, (1.755, 52.34)),
    (4.705, 0.0, None),
    (4.705, 2.406, (1.9229, 18.9)),
    (6.768, 19.319, None),  # 5
    (47.658, 9.624, (1.5691, 71.3)),
    (-18.522, 0.0, None),
    (-18.522, 1.086, (1.713, 53.83)),
    (27.158, 0.0, None),
    (27.158, 11.654, (1.5503, 75.5)),  # 10
    (-19.809, 5.848, None),
    (76.128, 6.699, (1.437, 95.1)),
    (-21.59, 0.0, None),
    (-21.59, 1.369, (1.7433, 49.24)),
    (48.985, 0.0, None),  # 15
    (48.985, 7.632, (1.437, 95.1)),
    (-30.604, 0.775, None),
    (63.412, 6.721, (1.4378, 94.52)),
    (-33.408, 0.0, None),
    (-33.408, 8.877, (1.8348, 42.73)),  # 20
    (-93.891, 1.558, None),
    (24.326, 6.609, (1.5928, 68.62)),
    (154.697, 0.997, None),
    (17.438, 5.953, (1.6921, 54.54)),
    (23.251, 15.5, None),  # 25
]

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
    11: 22,
    12: 24,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12585099B2/table-4")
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
