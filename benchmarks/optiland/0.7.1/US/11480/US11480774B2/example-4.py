"""US11480774B2/example-4: camera lens, 10 elements, 99.8 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 99.8 / 2.06
HALF_FIELD = 12.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (95.263, 3.83, (1.6516, 58.5)),  # 1
    (649.651, 0.6, None),
    (57.682, 4.08, (1.497, 81.5)),
    (132.836, 17.77, None),
    (42.816, 5.23, (1.497, 81.5)),  # 5
    (1608.281, 2.27, None),
    (-249.792, 1.4, (1.69895, 30.1)),
    (35.205, 9.28, None),
    (INF, 2.76, None),  # 9: stop
    (1240.892, 1.4, (1.59551, 39.2)),  # 10
    (49.699, 5.11, (1.90043, 37.4)),
    (-136.36, 1.5, None),
    (-81.577, 1.24, (1.72047, 34.7)),
    (53.156, 9.26, None),
    (74.049, 7.7, (1.8061, 33.3)),  # 15
    (-59.784, 18.1, None),
    (-44.83, 1.84, (1.84666, 23.8)),
    (-305.078, 0.5, None),
    (400.0, 2.51, (2.001, 29.1)),
    (-326.852, 21.99, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480774B2/example-4")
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
