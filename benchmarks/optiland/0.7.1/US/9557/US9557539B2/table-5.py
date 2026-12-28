"""US9557539B2/table-5: camera lens, 10 elements, 20 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 20 / 2.8
HALF_FIELD = 14.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.562, 1.0, (1.48749, 70.2)),  # 1
    (11.981, 4.593, None),
    (18.014, 3.274, (1.72916, 54.7)),
    (-34.66, 0.1, None),
    (14.376, 1.995, (1.816, 46.6)),  # 5
    (21.603, 1.765, None),
    (-48.22, 1.0, (1.6134, 44.3)),
    (9.158, 1.361, None),
    (INF, 1.4, None),  # 9: stop
    (-8.58, 1.0, (1.6134, 44.3)),  # 10
    (21.064, 2.832, (1.497, 81.6)),
    (-13.049, 0.1, None),
    (85.505, 3.224, (1.497, 81.6)),
    (-13.99, 0.1, None),
    (42.887, 2.31, (1.43875, 95)),  # 15
    (-20.872, 4.0, None),
    (48.657, 1.0, (1.65412, 39.7)),
    (16.978, 0.854, None),
    (22.498, 1.886, (1.7432, 49.3)),
    (177.055, 14.13, None),  # 20
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 0.996216, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557539B2/table-5")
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
