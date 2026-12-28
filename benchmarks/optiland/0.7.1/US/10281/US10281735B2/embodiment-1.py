"""US10281735B2/embodiment-1: camera lens, 7 elements, 52.13 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 52.13 / 1.45
HALF_FIELD = 22.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.0, (1.51633, 64.1)),  # 1
    (INF, 1.0, None),
    (52.473, 5.5, (1.7725, 49.6)),
    (435.079, 1.2, None),
    (26.238, 5.0, (1.83481, 42.7)),  # 5
    (43.542, 1.2, None),
    (73.396, 2.0, (1.64769, 33.8)),
    (17.407, 9.0, None),
    (INF, 7.5, None),  # 9: stop
    (-18.407, 2.0, (1.80518, 25.4)),  # 10
    (-1040.592, 6.5, (1.757, 47.8)),
    (-27.092, 0.2, None),
    (-161.527, 4.5, (1.883, 40.8)),
    (-34.946, 0.2, None),
    (86.504, 3.0, (1.804, 46.6)),  # 15
    (279.227, 37.71, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10281735B2/embodiment-1")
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
