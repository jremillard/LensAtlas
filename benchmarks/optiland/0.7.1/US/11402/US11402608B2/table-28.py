"""US11402608B2/table-28: camera lens, 12 elements, 83.33 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 83.33 / 1.46
HALF_FIELD = 14.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-166.238, 3.0, (1.51742, 52.4)),  # 1
    (159.56, 0.8, None),
    (116.386, 7.84, (1.43875, 95)),
    (669.523, 8.39, None),
    (248.804, 6.0, (1.497, 81.6)),  # 5
    (-4044.405, 0.5, None),
    (96.577, 8.97, (1.43875, 95)),
    (-2303.647, 24.01, None),
    (50.992, 6.4, (1.8707, 40.7)),
    (104.951, 0.3, None),  # 10
    (33.667, 11.4, (1.43875, 95)),
    (160.21, 1.44, None),
    (159.314, 2.0, (1.673, 38.2)),
    (22.145, 9.17, None),
    (INF, 4.88, None),  # 15: stop
    (-41.308, 1.3, (1.673, 38.2)),
    (29.149, 8.95, (1.8919, 37.1)),
    (-65.075, 1.58, None),
    (-42.277, 1.3, (1.738, 32.3)),
    (37.625, 8.12, (1.83481, 42.7)),  # 20
    (-54.553, 0.25, None),
    (304.201, 3.09, (1.7432, 49.3)),
    (-192.349, 37.97, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.50317, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -9.606e-07, -5.537e-09, 4.655e-12, 5.584e-15),
    23: (0.0, 1.495e-06, -5.883e-09, 1.234e-11, 4.457e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-28")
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
