"""US8363333B2/table-12: camera lens, 13 elements, 91.9 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 91.9 / 2.9
HALF_FIELD = 20.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.538, 4.1, (1.7859, 44.2)),  # 1
    (35.594, 0.2, (1.52972, 42.7)),
    (33.72, 13.488, None),
    (208.24, 6.492, (1.72916, 54.7)),
    (-129.319, 0.1, None),  # 5
    (67.597, 5.067, (1.60311, 60.7)),
    (284.751, 4.0, None),
    (247.385, 1.9, (1.58636, 60.9)),
    (38.19, 11.642, None),
    (-46.784, 3.5, (1.70154, 41.2)),  # 10
    (50.798, 12.0, (1.83481, 42.7)),
    (-48.366, 16.732, None),
    (INF, 29.388, None),  # 13: stop
    (184.388, 5.106, (1.497, 81.6)),
    (-70.955, 0.1, None),  # 15
    (69.827, 7.101, (1.60311, 60.7)),
    (-66.871, 3.109, (1.84666, 23.8)),
    (-1195.434, 2.5, None),
    (237.947, 1.9, (1.72342, 38)),
    (43.093, 3.074, None),  # 20
    (188.099, 1.9, (1.6516, 58.4)),
    (52.498, 2.003, None),
    (51.712, 4.796, (1.80518, 25.5)),
    (199.918, 68.529043, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.228e-07, -9.532e-11, 4.014e-13, -3.39e-16),
    8: (0.0, 7.363e-07, 3.207e-10, 8.214e-13, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8363333B2/table-12")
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
