"""US11372206B2/example-2: camera lens, 14 elements, 94.82 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 94.82 / 2.92
HALF_FIELD = 12.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (120.877, 4.52, (1.7725, 49.6)),  # 1
    (-109.752, 0.2, None),
    (49.078, 3.96, (1.6968, 55.5)),
    (549.22, 1.14, None),
    (-138.305, 1.2, (1.84666, 23.8)),  # 5
    (73.379, 0.2, None),
    (42.661, 3.75, (1.59522, 67.7)),
    (112.382, 1.65, None),
    (106.128, 1.1, (1.801, 35)),
    (36.169, 2.95, None),  # 10
    (-141.363, 1.1, (1.883, 40.8)),
    (30.61, 3.45, (1.95906, 17.5)),
    (103.569, 21.57, None),
    (INF, 0.94, None),  # 14: stop
    (140.927, 4.17, (1.6968, 55.5)),  # 15
    (-53.458, 0.2, None),
    (53.875, 6.89, (1.59522, 67.7)),
    (-28.821, 1.1, (1.84666, 23.8)),
    (-63.777, 1.6, None),
    (-66.701, 3.42, (1.84666, 23.8)),  # 20
    (-24.953, 1.1, (1.673, 38.1)),
    (53.309, 35.72, None),
    (-30.14, 1.5, (1.48749, 70.2)),
    (-671.724, 0.2, None),
    (93.67, 4.77, (1.51432, 64.7)),  # 25
    (-130.451, 14.11, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11372206B2/example-2")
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
