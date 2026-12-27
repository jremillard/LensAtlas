"""US7924510B2/example-12: camera lens, 6 elements, 5.72 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.72 / 2
HALF_FIELD = 27.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-45.5, 0.64934, (1.5168, 64.2)),  # 1
    (5.315, 2.1325, None),
    (-15.3375, 3.99934, (1.80518, 25.4)),
    (-11.5509, 3.9993, None),
    (7.744, 3.63714, (1.713, 53.9)),  # 5
    (-12.7625, 0.1, None),
    (INF, 0.70057, None),  # 7: stop
    (-8.3902, 2.39743, (1.80518, 25.4)),
    (8.3902, 0.52737, None),
    (-142.207, 1.65159, (1.713, 53.9)),  # 10
    (-8.9239, 0.10022, None),
    (9.1305, 3.99965, (1.713, 53.9)),
    (-46.9713, 6.459337, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-12")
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
