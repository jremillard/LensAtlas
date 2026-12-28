"""US10254520B2/example-1: camera lens, 18 elements, 82.58 mm, f/4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 82.58 / 4.55
HALF_FIELD = 14.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.463, 2.5, (1.84666, 23.8)),  # 1
    (53.64, 0.17, None),
    (54.383, 7.488, (1.49782, 82.57)),
    (351.083, 0.1, None),
    (103.602, 4.963, (1.48749, 70.31)),  # 5
    (-1689.645, 1.0, None),
    (77.466, 1.0, (1.6968, 55.52)),
    (31.428, 8.906, None),
    (-60.298, 1.0, (1.456, 91.36)),
    (86.778, 20.9, None),  # 10
    (45.641, 4.728, (1.84666, 23.8)),
    (-174.683, 8.745, None),
    (-70.155, 5.44, (1.456, 91.36)),
    (-54.126, 1.0, (1.78472, 25.64)),
    (243.505, 2.485, None),  # 15
    (-38.089, 1.0, (1.902, 25.26)),
    (-88.608, 12.633, None),
    (INF, 1.0, None),  # 18: stop
    (64.422, 5.197, (1.49782, 82.57)),
    (-60.192, 0.1, None),  # 20
    (92.117, 1.646, (1.95, 29.37)),
    (26.483, 7.056, (1.62004, 36.4)),
    (-125.542, 25.494, None),
    (-34.179, 1.544, (1.68893, 31.16)),
    (-104.367, 0.155, None),  # 25
    (60.179, 4.668, (1.49782, 82.57)),
    (-70.045, 8.001, None),
    (407.807, 2.142, (2.00069, 25.46)),
    (-276.079, 23.789, None),
    (62.597, 2.0, (1.85026, 32.35)),  # 30
    (17.984, 7.208, (1.78472, 25.64)),
    (170.439, 3.275, None),
    (-35.863, 1.5, (1.90366, 31.27)),
    (-148.251, 38.461149, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10254520B2/example-1")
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
