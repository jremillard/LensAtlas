"""US9201219B2/table-70: camera lens, 10 elements, 90.23 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 90.23 / 2.88
HALF_FIELD = 21.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (703.402, 2.5, (1.83481, 42.7)),  # 1
    (47.731, 11.46, None),
    (59.24, 7.47, (1.8061, 33.3)),
    (-1086.874, 3.02, None),
    (66.76, 11.0, (1.497, 81.6)),  # 5
    (-127.022, 6.29, None),
    (-111.96, 1.8, (1.56732, 42.8)),
    (108.311, 5.4, None),
    (INF, 10.55, None),  # 9: stop
    (-31.687, 2.0, (1.69895, 30)),  # 10
    (159.164, 8.64, (1.497, 81.6)),
    (-31.846, 0.25, None),
    (66.774, 4.96, (1.80139, 45.5)),
    (-154.236, 5.5, None),
    (292.195, 1.65, (1.69895, 30)),  # 15
    (52.984, 4.05, None),
    (117.847, 5.3, (1.80518, 25.5)),
    (-70.243, 4.89, None),
    (-59.221, 1.65, (1.6398, 34.6)),
    (142.919, 68.913713, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.254e-06, -2.444e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-70")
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
