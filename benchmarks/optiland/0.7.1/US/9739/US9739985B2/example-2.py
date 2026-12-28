"""US9739985B2/example-2: camera lens, 14 elements, 22.66 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.66 / 1.58
HALF_FIELD = 29.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-45.01, 4.8, (1.491, 57.58)),  # 1: stop
    (-82.51, 1.86, None),
    (119.148, 2.0, (1.48749, 70.23)),
    (27.331, 7.0, None),
    (132.92, 3.5, (1.80518, 25.42)),  # 5
    (INF, 6.16, None),
    (-33.923, 1.6, (1.497, 81.54)),
    (154.987, 18.45, None),
    (95.485, 6.71, (1.7859, 44.2)),
    (-93.954, 0.83, None),  # 10
    (53.98, 8.19, (1.834, 37.16)),
    (-78.372, 1.6, (1.84666, 23.78)),
    (106.528, 24.96, None),
    (54.212, 4.19, (1.51633, 64.14)),
    (-267.008, 2.55, None),  # 15
    (-73.156, 0.2, (1.52516, 53.74)),
    (-93.736, 1.2, (1.64769, 33.79)),
    (50.386, 6.06, None),
    (-31.067, 1.26, (1.76182, 26.52)),
    (44.831, 7.23, (1.618, 63.33)),  # 20
    (-34.856, 3.41, None),
    (220.805, 6.35, (1.801, 34.97)),
    (-44.758, 0.5, None),
    (82.809, 5.45, (1.618, 63.33)),
    (-113.748, 10.32, None),  # 25
    (INF, 32.0, (1.51633, 64.14)),
    (INF, 0.001517, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A17
    1: (-2.7005374, 1.4741017e-19, 3.3430787e-05, -3.4337147e-07, -6.7188109e-08, 1.2376254e-09, 7.957935e-11, -4.5141233e-13, -1.2115281e-13, 2.7797258e-16, 1.0756097e-16, -1.8774987e-19, -4.802893e-20, 5.5282812e-23, 8.4608621e-24, -5.6796018e-27),
    2: (-20.100779, -6.1281958e-19, 2.8512713e-05, -1.0495234e-06, 4.0002032e-08, -4.4932294e-09, 1.2089807e-10, 7.4038285e-12, -2.8146742e-13, -6.4886087e-15, 1.9455449e-16, 6.164755e-18, -1.7241914e-20, -4.9135158e-21, -1.392927e-23, 1.4686884e-24),
    16: (0.0, -2.0731513e-18, 7.7053899e-05, -1.0684122e-04, 5.5079146e-05, -1.4554614e-05, 1.5630904e-06, 1.315819e-07, -5.3781743e-08, 4.0392333e-09, 2.9972842e-10, -6.2537111e-11, 2.1387444e-12, 1.902056e-13, -1.7171442e-14, 3.9503356e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9739985B2/example-2")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[24:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
