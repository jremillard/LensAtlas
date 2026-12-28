"""US11480774B2/example-5: camera lens, 12 elements, 70.5 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 70.5 / 2.06
HALF_FIELD = 17.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (160.786, 3.28, (1.618, 63.4)),  # 1
    (-246.681, 0.44, None),
    (47.383, 2.54, (1.618, 63.4)),
    (73.887, 10.79, None),
    (35.467, 3.79, (1.59282, 68.6)),  # 5
    (124.087, 2.75, None),
    (-111.848, 1.13, (1.64769, 33.8)),
    (34.39, 4.52, None),
    (INF, 2.29, None),  # 9: stop
    (178.572, 1.14, (1.84666, 23.8)),  # 10
    (36.744, 4.69, (1.91082, 35.3)),
    (-68.645, 2.29, None),
    (-79.997, 1.04, (1.72047, 34.7)),
    (49.549, 0.5, None),
    (74.169, 1.92, (1.83481, 42.7)),  # 15
    (-1706.731, 2.17, None),
    (-160.149, 1.99, (1.95906, 17.5)),
    (-51.113, 1.24, None),
    (-56.641, 0.94, (1.738, 32.3)),
    (56.641, 5.67, None),  # 20
    (50.199, 9.35, (1.83481, 42.7)),
    (-55.426, 10.9, None),
    (-32.731, 1.6, (1.84666, 23.8)),
    (-91.287, 17.89, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480774B2/example-5")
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
