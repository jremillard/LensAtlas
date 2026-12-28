"""US8941921B2/example-2: telephoto lens, 15 elements, 132.3 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 132.3 / 1.8
HALF_FIELD = 9.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (187.7777, 7.0, (1.618, 63.37)),  # 1
    (-496.3475, 0.2, None),
    (103.035, 7.0, (1.618, 63.37)),
    (361.8571, 0.2, None),
    (73.1998, 12.0, (1.49782, 82.51)),  # 5
    (-276.4051, 3.0, (1.834807, 42.72)),
    (139.3412, 8.016, None),
    (82.008, 2.5, (1.60342, 38.01)),
    (36.2666, 12.0, (1.49782, 82.51)),
    (-432.9076, 3.0, None),  # 10
    (-322.8976, 2.5, (1.57957, 53.71)),
    (46.9288, 5.14, None),
    (-1251.6819, 4.0, (1.84666, 23.78)),
    (-88.6342, 2.0, (1.5168, 64.11)),
    (46.3513, 15.826, None),  # 15
    (INF, 2.0, None),  # 16: stop
    (100.2261, 2.0, (1.6727, 32.11)),
    (35.6468, 7.5, (1.729157, 54.66)),
    (-100.6435, 2.0, None),
    (-149.036, 4.0, (1.84666, 23.78)),  # 20
    (-46.1845, 1.5, (1.62374, 47.05)),
    (41.744, 8.298, None),
    (51.6961, 7.0, (1.729157, 54.66)),
    (-53.1754, 2.0, (1.72825, 28.46)),
    (3202.3299, 41.818328, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8941921B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
