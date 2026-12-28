"""US9297984B2/example-1: telephoto lens, 17 elements, 293.568 mm, f/4.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 293.568 / 4.06
HALF_FIELD = 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (132.985, 6.746, (1.48749, 70.23)),  # 1
    (833.805, 6.5, None),
    (56.824, 13.5, (1.497, 81.54)),
    (-18692.587, 0.1, None),
    (2292.831, 2.0, (1.83481, 42.71)),  # 5
    (194.055, 22.0, None),
    (58.436, 2.0, (1.79952, 42.22)),
    (31.339, 11.474, (1.43875, 94.93)),
    (-283.074, 1.6, None),
    (114.275, 6.289, (1.7552, 27.51)),  # 10
    (-67.671, 2.0, (1.91082, 35.25)),
    (130.501, 2.322, None),
    (-202.441, 1.5, (1.7859, 44.2)),
    (1233.704, 16.0, None),
    (INF, 6.0, None),  # 15: stop
    (282.863, 2.2, (1.84666, 23.78)),
    (-124.87, 0.1, None),
    (-110.471, 0.9, (1.80139, 45.45)),
    (38.312, 25.067, None),
    (39.801, 1.0, (1.92286, 18.9)),  # 20
    (22.065, 4.963, (1.58267, 46.42)),
    (-136.632, 0.1, None),
    (INF, 3.0, None),
    (112.013, 3.0, (1.84666, 23.78)),
    (-47.684, 0.1, None),  # 25
    (-51.871, 0.9, (1.804, 46.57)),
    (24.988, 5.044, None),
    (-37.965, 0.8, (1.6968, 55.53)),
    (77.357, 3.3, None),
    (95.0, 3.393, (1.72342, 37.95)),  # 30
    (-82.082, 0.1, None),
    (55.512, 5.5, (1.51633, 64.14)),
    (-51.01, 39.187845, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9297984B2/example-1")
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
