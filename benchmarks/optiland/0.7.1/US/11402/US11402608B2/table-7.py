"""US11402608B2/table-7: camera lens, 12 elements, 83.42 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 83.42 / 1.46
HALF_FIELD = 14.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-189.565, 3.0, (1.6134, 44.3)),  # 1
    (122.53, 1.01, None),
    (100.426, 10.6, (1.43875, 95)),
    (-1550.216, 3.14, None),
    (200.965, 5.07, (1.883, 40.8)),  # 5
    (637.929, 0.5, None),
    (106.673, 8.51, (1.43875, 95)),
    (-2149.801, 23.43, None),
    (46.311, 7.31, (1.8707, 40.7)),
    (93.871, 0.3, None),  # 10
    (37.788, 10.88, (1.43875, 95)),
    (213.732, 0.93, None),
    (238.884, 2.5, (1.673, 38.3)),
    (22.724, 8.9, None),
    (INF, 4.81, None),  # 15: stop
    (-42.077, 1.3, (1.673, 38.3)),
    (29.272, 8.62, (1.8919, 37.1)),
    (-74.73, 1.44, None),
    (-48.21, 1.3, (1.738, 32.3)),
    (34.393, 8.38, (1.83481, 42.7)),  # 20
    (-63.703, 0.25, None),
    (206.484, 3.46, (1.6935, 53.2)),
    (-144.341, 38.06, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.494949, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.01e-06, -7.022e-09, 7.043e-12, -5.523e-15, -4.109e-18),
    23: (0.0, 1.762e-06, -6.4e-09, 1.058e-11, -6.034e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-7")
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
