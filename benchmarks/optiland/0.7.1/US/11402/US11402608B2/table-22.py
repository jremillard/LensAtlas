"""US11402608B2/table-22: camera lens, 11 elements, 83.33 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 83.33 / 1.47
HALF_FIELD = 14.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-139.88, 3.0, (1.6134, 44.3)),  # 1
    (112.158, 1.58, None),
    (116.552, 7.98, (1.43875, 95)),
    (-8383.964, 0.61, None),
    (223.014, 5.02, (1.91082, 35.2)),  # 5
    (1115.178, 0.5, None),
    (97.484, 10.53, (1.43875, 95)),
    (-278.224, 24.35, None),
    (50.692, 8.37, (1.8707, 40.7)),
    (111.676, 0.3, None),  # 10
    (35.422, 11.49, (1.43875, 95)),
    (218.664, 1.1, None),
    (255.875, 2.21, (1.673, 38.3)),
    (22.738, 8.94, None),
    (INF, 5.75, None),  # 15: stop
    (-37.151, 1.3, (1.64769, 33.8)),
    (29.471, 13.1, (1.8707, 40.7)),
    (-48.561, 2.0, (1.5927, 35.3)),
    (-141.966, 0.25, None),
    (272.103, 3.91, (1.7645, 49.1)),  # 20
    (-88.917, 37.97, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.518971, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, -1.04e-06, -4.528e-09, 5.251e-13, 7.851e-15, -1.355e-17),
    21: (0.0, 1.38e-06, -4.736e-09, 6.78e-12, 9.913e-16, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-22")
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
