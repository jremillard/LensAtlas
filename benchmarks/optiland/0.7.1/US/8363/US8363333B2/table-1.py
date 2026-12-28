"""US8363333B2/table-1: camera lens, 13 elements, 87.8 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 87.8 / 2.9
HALF_FIELD = 21.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.123, 2.8, (1.83481, 42.7)),  # 1
    (32.887, 0.2, (1.52972, 42.7)),
    (33.171, 15.376, None),
    (699.593, 4.885, (1.72916, 54.7)),
    (-111.36, 0.598, None),  # 5
    (64.628, 5.547, (1.60311, 60.7)),
    (712.985, 4.0, None),
    (5081.191, 1.8, (1.56384, 60.8)),
    (41.787, 8.561, None),
    (-46.495, 2.864, (1.70154, 41.2)),  # 10
    (46.802, 12.662, (1.83481, 42.7)),
    (-47.158, 16.653, None),
    (INF, 30.475, None),  # 13: stop
    (227.574, 5.068, (1.497, 81.6)),
    (-69.143, 0.1, None),  # 15
    (71.76, 6.853, (1.58913, 61.2)),
    (-66.74, 3.588, (1.84666, 23.8)),
    (-825.523, 2.5, None),
    (209.91, 2.579, (1.72342, 38)),
    (44.996, 2.602, None),  # 20
    (130.425, 1.9, (1.60311, 60.7)),
    (49.011, 2.134, None),
    (50.187, 4.266, (1.80518, 25.5)),
    (132.716, 67.930463, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 3.35e-07, 1.236e-11, -2.339e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8363333B2/table-1")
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
