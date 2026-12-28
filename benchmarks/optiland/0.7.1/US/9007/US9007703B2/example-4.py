"""US9007703B2/example-4: camera lens, 9 elements, 50 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 50 / 2.83
HALF_FIELD = 16.591

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.0919, 3.4, (1.805181, 25.42)),  # 1
    (78.2611, 0.8, None),
    (84.8565, 1.9, (1.698947, 30.13)),
    (18.143, 14.2, None),
    (25.7196, 7.0, (1.743997, 44.79)),  # 5
    (-26.0123, 1.5, (1.581439, 40.75)),
    (-1407.43, 2.404, None),
    (INF, 7.2, None),  # 8: stop
    (-22.7294, 1.4, (1.72825, 28.46)),
    (31.5074, 2.0, None),  # 10
    (-38.9885, 3.1, (1.620411, 60.29)),
    (-22.728, 0.2, None),
    (47.0519, 3.7, (1.693495, 50.81)),
    (-33.123, 1.1, None),
    (-190.248, 1.6, (1.743997, 44.79)),  # 15
    (26.9892, 0.8, None),
    (28.9798, 4.7, (1.581439, 40.75)),
    (-86.9708, 38.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9007703B2/example-4")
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
