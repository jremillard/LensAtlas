"""US12585099B2/table-3: microscope objective, 12 elements, 6.57 mm, f/1.119. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.57 / 1.119
HALF_FIELD = 2.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -53.475, None),  # 1: stop
    (105.919, 1.0, (1.755, 52.34)),
    (8.942, 0.0, None),
    (8.942, 13.561, (1.9229, 18.9)),
    (7.397, 20.855, None),  # 5
    (48.946, 5.585, (1.5691, 71.3)),
    (-20.204, 0.0, None),
    (-20.204, 1.045, (1.713, 53.83)),
    (23.619, 0.0, None),
    (23.619, 11.429, (1.5503, 75.5)),  # 10
    (-19.013, 2.879, None),
    (111.823, 7.379, (1.437, 95.1)),
    (-42.672, 0.0, None),
    (-42.672, 1.017, (1.7433, 49.24)),
    (21.831, 0.0, None),  # 15
    (21.831, 4.069, (1.437, 95.1)),
    (-41.007, 26.733, None),
    (29.26, 5.812, (1.4378, 94.52)),
    (-29.294, 0.0, None),
    (-29.294, 7.233, (1.8348, 42.73)),  # 20
    (-76.699, 6.953, None),
    (40.292, 2.433, (1.5928, 68.62)),
    (600.375, 0.2, None),
    (18.576, 5.64, (1.6921, 54.54)),
    (48.665, 15.216, None),  # 25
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
    lens = Optic("US12585099B2/table-3")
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
