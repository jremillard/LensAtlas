"""US8587877B2/table-5: wide-angle lens, 10 elements, 8.007 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 8.007 / 3.61
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.961, 2.0, (1.72916, 54.7)),  # 1
    (15.372, 10.58, None),
    (INF, 1.5, (1.48749, 70.4)),
    (10.211, 7.841, None),
    (-19.482, 1.0, (1.48749, 70.4)),  # 5
    (29.757, 2.332, (1.76182, 26.6)),
    (-27.431, 0.15, None),
    (27.364, 1.663, (1.84666, 23.8)),
    (-124.052, 0.15, None),
    (12.742, 2.441, (1.6398, 34.6)),  # 10
    (-15.336, 1.041, (1.84666, 23.8)),
    (13.429, 1.6, None),
    (INF, 1.6, None),  # 13: stop
    (-298.95, 0.6, (1.84666, 23.8)),
    (11.806, 3.182, (1.618, 63.4)),  # 15
    (-13.239, 4.65, None),
    (29.475, 3.835, (1.618, 63.4)),
    (-33.359, 15.421323, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587877B2/table-5")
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
