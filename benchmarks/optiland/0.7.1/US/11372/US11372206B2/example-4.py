"""US11372206B2/example-4: camera lens, 15 elements, 99.3 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 99.3 / 2.92
HALF_FIELD = 12.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (159.686, 4.4, (1.804, 46.5)),  # 1
    (-161.368, 0.2, None),
    (45.012, 4.12, (1.755, 52.3)),
    (121.651, 2.04, None),
    (-201.515, 1.2, (1.89286, 20.4)),  # 5
    (102.603, 1.41, None),
    (84.89, 0.97, (2.001, 29.1)),
    (28.65, 0.52, None),
    (29.222, 6.49, (1.83481, 42.7)),
    (-238.917, 1.54, None),  # 10
    (227.73, 1.0, (1.95375, 32.3)),
    (34.625, 3.66, None),
    (-85.745, 1.0, (1.72, 46)),
    (33.107, 4.37, (1.95906, 17.5)),
    (1872.863, 30.14, None),  # 15
    (INF, 0.68, None),  # 16: stop
    (120.208, 4.94, (1.59522, 67.7)),
    (-50.412, 2.74, None),
    (54.708, 6.46, (1.48749, 70.2)),
    (-34.258, 1.1, (1.84666, 23.8)),  # 20
    (-68.301, 1.94, None),
    (-48.064, 1.1, (1.83481, 42.7)),
    (58.225, 12.73, None),
    (183.255, 6.51, (1.60342, 38)),
    (-36.485, 43.62, None),  # 25
    (-63.376, 1.5, (1.95906, 17.5)),
    (-524.534, 0.54, None),
    (-181.278, 2.0, (2.001, 29.1)),
    (-1831.006, 11.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11372206B2/example-4")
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
