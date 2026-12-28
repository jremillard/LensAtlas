"""US8363333B2/table-4: camera lens, 14 elements, 87.8 mm, f/2.9. Optiland 0.7.1.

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
    (60.691, 2.8, (1.83481, 42.7)),  # 1
    (34.055, 0.2, (1.52972, 42.7)),
    (34.313, 11.74, None),
    (392.42, 4.85, (1.72916, 54.7)),
    (-142.5, 3.94, None),  # 5
    (79.022, 5.74, (1.60311, 60.7)),
    (-369.6, 5.04, None),
    (-3173.773, 1.8, (1.56384, 60.8)),
    (43.0, 8.29, None),
    (-46.311, 2.5, (1.70154, 41.2)),  # 10
    (46.311, 12.26, (1.83481, 42.7)),
    (-46.311, 17.3, None),
    (INF, 31.32, None),  # 13: stop
    (181.168, 5.17, (1.497, 81.6)),
    (-71.4, 0.1, None),  # 15
    (71.4, 6.69, (1.58913, 61.2)),
    (-71.4, 2.59, (1.84666, 23.8)),
    (-2264.952, 2.5, None),
    (104.493, 0.2, (1.52972, 42.7)),
    (78.389, 1.9, (1.72342, 38)),  # 20
    (41.3, 3.31, None),
    (200.336, 1.9, (1.60311, 60.7)),
    (50.922, 1.83, None),
    (47.859, 4.0, (1.80518, 25.5)),
    (98.79, 67.962908, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 4.167e-07, -6.2e-11, -2.212e-13),
    19: (0.0, -4.069e-07, 3.096e-10, -9.349e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8363333B2/table-4")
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
