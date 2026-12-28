"""US11402608B2/table-10: camera lens, 12 elements, 82.48 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 82.48 / 1.46
HALF_FIELD = 14.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-188.447, 3.0, (1.58144, 40.7)),  # 1
    (118.858, 1.0, None),
    (97.721, 10.75, (1.43875, 95)),
    (1352.241, 3.48, None),
    (193.762, 5.04, (1.91082, 35.2)),  # 5
    (594.289, 0.5, None),
    (104.334, 8.43, (1.43875, 95)),
    (-1852.971, 21.44, None),
    (46.207, 6.77, (1.883, 40.8)),
    (92.373, 0.3, None),  # 10
    (37.808, 10.95, (1.43875, 95)),
    (218.126, 0.93, None),
    (236.963, 2.5, (1.673, 38.3)),
    (22.785, 8.94, None),
    (INF, 4.89, None),  # 15: stop
    (-41.945, 1.3, (1.673, 38.3)),
    (28.925, 8.76, (1.8919, 37.1)),
    (-74.873, 1.47, None),
    (-48.118, 1.3, (1.738, 32.3)),
    (34.028, 8.24, (1.83481, 42.7)),  # 20
    (-63.739, 0.25, None),
    (211.2, 3.59, (1.72903, 54)),
    (-156.194, 37.97, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.492412, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.01e-06, -7.022e-09, 7.043e-12, -5.523e-15, -4.109e-18),
    23: (0.0, 1.762e-06, -6.4e-09, 1.058e-11, -6.034e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-10")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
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
