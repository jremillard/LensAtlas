"""US11262563B2/example-1: camera lens, 8 elements, 23.689 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 23.689 / 2.06
HALF_FIELD = 31.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.98019, 0.59, (1.71736, 29.51)),  # 1
    (12.429, 2.67, (1.883, 39.22)),
    (64.17602, 1.57, None),
    (INF, 5.88, None),  # 4: stop
    (-10.58606, 0.61, (1.69895, 30.05)),  # 5
    (42.295, 4.35, (1.7725, 49.61)),
    (-15.33039, 0.2, None),
    (34.72225, 5.0, (1.8078, 40.86)),
    (-33.47682, 1.1, None),
    (666.57127, 2.84, (1.51633, 64.06)),  # 10
    (135.03773, 5.86, None),
    (-15.17144, 0.74, (1.69895, 30.05)),
    (INF, 0.1, None),
    (82.50113, 1.98, (1.883, 39.22)),
    (INF, 3.504, None),  # 15
    (INF, 1.3, (1.5168, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, -1.5217964e-04, 2.4706739e-04, -1.9986864e-04, 1.0534079e-04, -3.4430391e-05, 6.9668708e-06, -8.2587997e-07, 4.6910827e-08, -5.798158e-10, 2.2371123e-10, -6.8464232e-11, 7.0551541e-12, -3.2955028e-13, 6.0646736e-15, -3.1163867e-18, -7.1851751e-19, 1.1695193e-20, 1.864465e-21),
    9: (0.0, 4.6707088e-04, -1.0166693e-04, 3.6407193e-05, -1.3756074e-05, 5.1076177e-06, -1.2536522e-06, 1.9023164e-07, -1.558771e-08, 2.8140078e-10, 3.263645e-11, 5.0343516e-12, -1.2681241e-12, 8.7906193e-14, -2.0482602e-15, -4.9884016e-19, 5.273262e-19, -1.8316881e-19, 8.413898e-21),
    10: (0.0, 6.9988571e-04, -7.8490068e-05, -2.3476671e-05, 1.7123418e-05, -4.1267936e-06, 5.0213388e-07, -1.9486235e-09, -8.2542881e-09, 1.015163e-09, -3.1786078e-11, -2.6828331e-12, 1.9590923e-13, 6.6935119e-15, -8.573523e-16, -4.4918245e-18, 1.6151998e-18, 8.0183252e-20, -8.8086271e-21),
    11: (0.0, -2.3771611e-04, 1.7211189e-04, -4.3702546e-06, -1.5476285e-05, 5.28845e-06, -6.7258964e-07, 1.391751e-09, 1.0109269e-08, -1.2035642e-09, 5.9393956e-11, -3.9309708e-12, 6.5830604e-13, -5.2709876e-14, 1.1668344e-15, 2.1822742e-17, 3.534685e-19, 3.5695647e-19, -3.5705496e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262563B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 15, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
