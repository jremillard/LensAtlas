"""US11402608B2/table-4: camera lens, 11 elements, 83.33 mm, f/1.46. Optiland 0.7.1.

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
HALF_FIELD = 14.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-143.184, 3.0, (1.56732, 42.8)),  # 1
    (101.361, 1.53, None),
    (106.983, 8.95, (1.43875, 95)),
    (806.223, 2.83, None),
    (225.248, 4.81, (1.95375, 32.3)),  # 5
    (792.108, 0.5, None),
    (96.169, 10.83, (1.43875, 95)),
    (-270.74, 23.6, None),
    (50.974, 7.99, (1.883, 40.8)),
    (112.036, 0.3, None),  # 10
    (35.626, 11.15, (1.43875, 95)),
    (227.304, 1.13, None),
    (268.804, 3.12, (1.673, 38.3)),
    (22.716, 9.42, None),
    (INF, 5.7, None),  # 15: stop
    (-38.353, 1.3, (1.64769, 33.8)),
    (32.259, 13.18, (1.883, 40.8)),
    (-60.377, 2.0, (1.5927, 35.3)),
    (-128.239, 0.39, None),
    (331.687, 4.04, (1.72903, 54)),  # 20
    (-78.431, 37.97, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.501102, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, -1.321e-06, -4.141e-09, 3.165e-12, 4.443e-15, -1.468e-17),
    21: (0.0, 8.709e-07, -5.206e-09, 1.132e-11, -9.868e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-4")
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
