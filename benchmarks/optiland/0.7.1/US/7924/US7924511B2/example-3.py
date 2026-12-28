"""US7924511B2/example-3: camera lens, 9 elements, 86 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 86 / 1.44
HALF_FIELD = 14.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.8417, 11.2, (1.603, 65.47)),  # 1
    (448.8233, 0.1, None),
    (44.0159, 7.6, (1.804, 46.58)),
    (67.5908, 4.64, None),
    (204.7044, 2.3, (1.6727, 32.11)),  # 5
    (28.5061, 10.7, None),
    (INF, 13.60145, None),  # 7: stop
    (44.3052, 4.2, (1.83481, 42.72)),
    (701.4073, 2.5, None),
    (-84.1675, 1.5, (1.62004, 36.3)),  # 10
    (40.6158, 7.0, None),
    (-34.0106, 1.5, (1.6727, 32.11)),
    (-156.805, 7.6, (1.83481, 42.72)),
    (-43.4693, 0.1, None),
    (97.7847, 3.6, (1.6968, 55.52)),  # 15
    (-81.5801, 2.09728, None),
    (329.9899, 2.0, (1.7725, 49.61)),
    (780.7371, 38.120296, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924511B2/example-3")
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
