"""US11480774B2/example-2: camera lens, 9 elements, 82.48 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 82.48 / 1.86
HALF_FIELD = 14.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (103.406, 3.5, (1.6516, 58.5)),  # 1
    (1155.186, 0.5, None),
    (52.833, 4.34, (1.497, 81.5)),
    (140.084, 7.96, None),
    (34.258, 5.88, (1.59522, 67.7)),  # 5
    (189.23, 2.21, None),
    (1168.433, 1.5, (1.69895, 30.1)),
    (28.297, 10.57, None),
    (INF, 2.29, None),  # 9: stop
    (230.601, 1.3, (1.72047, 34.7)),  # 10
    (43.406, 3.9, (1.90043, 37.4)),
    (-159.612, 3.01, None),
    (-72.8, 1.15, (1.72916, 54.7)),
    (43.884, 8.88, None),
    (60.674, 7.82, (1.804, 46.5)),  # 15
    (-51.099, 15.13, None),
    (-33.223, 1.7, (1.84666, 23.8)),
    (-69.22, 16.84, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480774B2/example-2")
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
