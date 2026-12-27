"""US8441739B2/table-1: camera lens, 20 elements, 71.4 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 71.4 / 4.1
HALF_FIELD = 17.107

ROWS = [  # radius, thickness, (index, Abbe number)
    (107.5999, 2.5, (1.833378, 33.17)),  # 1
    (62.4829, 8.8, (1.49782, 82.52)),
    (-3786.7547, 0.1, None),
    (62.192, 8.5, (1.49782, 82.52)),
    (2842.4167, 1.5, None),  # 5
    (2570.3752, 2.0, (1.824372, 41.37)),
    (33.8242, 5.9498, None),
    (-74.3443, 1.8, (1.488625, 71.58)),
    (36.7151, 4.7771, (1.84666, 23.78)),
    (-780.6979, 2.6316, None),  # 10
    (-49.1692, 1.8, (1.729157, 54.66)),
    (487.4476, 19.359, None),
    (133.3716, 3.4283, (1.729157, 54.66)),
    (-119.7323, 0.1, None),
    (146.3097, 2.0, (1.834, 37.16)),  # 15
    (42.6439, 5.9, (1.603001, 65.46)),
    (-89.8556, 13.065, None),
    (-50.0, 2.0, (1.761705, 29.19)),
    (-69.7595, 18.897, None),
    (INF, 0.0, None),  # 20: stop
    (52.0128, 3.7289, (1.716445, 55.44)),
    (-358.6198, 0.1, None),
    (44.5918, 4.0, (1.49782, 82.52)),
    (-375.0581, 2.0, (1.849814, 30.97)),
    (50.795, 18.7122, None),  # 25
    (INF, 2.0, None),
    (69.5944, 3.4, (1.80809, 22.79)),
    (-100.4799, 1.6, (1.657677, 54.98)),
    (34.2068, 2.641, None),
    (-346.143, 1.6, (1.841009, 30.09)),  # 30
    (70.2413, 3.0, None),
    (55.6811, 3.9, (1.514739, 64.49)),
    (-95.4983, 0.1, None),
    (59.3918, 3.9, (1.514062, 64.62)),
    (-131.7941, 4.9899, None),  # 35
    (-37.0818, 1.9, (1.800999, 34.96)),
    (-73.3082, 51.904223, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8441739B2/table-1")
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
