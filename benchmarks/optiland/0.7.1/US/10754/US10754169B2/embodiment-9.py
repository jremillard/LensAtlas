"""US10754169B2/embodiment-9: telephoto lens, 11 elements, 50.19 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 50.19 / 1.86
HALF_FIELD = 10.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.273, 6.04, (1.6968, 55.5)),  # 1
    (1826.364, 0.15, None),
    (30.464, 3.08, (1.7725, 49.6)),
    (49.464, 2.74, None),
    (657.299, 1.2, (1.72151, 29.2)),  # 5
    (19.848, 9.72, None),
    (26.307, 3.42, (1.6968, 55.5)),
    (-1022.91, 1.85, None),
    (INF, 2.15, None),  # 9: stop
    (2435.118, 0.8, (1.48749, 70.2)),  # 10
    (27.805, 3.89, None),
    (-35.291, 2.11, (1.92286, 20.9)),
    (-18.463, 0.8, (1.56732, 42.8)),
    (30.158, 2.88, None),
    (23.307, 9.52, (1.497, 81.5)),  # 15
    (-14.956, 1.0, (1.85478, 24.8)),
    (-42.64, 0.15, None),
    (46.598, 6.33, (1.90366, 31.3)),
    (-37.059, 5.81, None),
    (-20.51, 1.0, (1.72825, 28.5)),  # 20
    (-196.162, 9.99, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754169B2/embodiment-9")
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
