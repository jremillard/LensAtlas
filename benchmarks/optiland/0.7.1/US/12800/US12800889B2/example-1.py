"""US12800889B2/example-1: camera lens, 13 elements, 87.497 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 87.497 / 1.86
HALF_FIELD = 21.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.914, 6.995, (1.84666, 23.8)),  # 1
    (166.537, 0.2, None),
    (47.658, 7.58, (1.59319, 67.9)),
    (33336.213, 2.0, (1.84666, 23.8)),
    (30.363, 2.896, None),  # 5
    (40.058, 5.343, (1.59319, 67.9)),
    (165.681, 2.675, None),
    (362.425, 3.014, (1.945944, 18)),
    (-100.065, 1.1, (1.85, 27)),
    (62.769, 13.768, None),  # 10
    (INF, 4.479, None),  # 11: stop
    (-39.802, 1.1, (1.72, 43.6)),
    (5040.621, 0.2, None),
    (65.807, 6.882, (1.6968, 55.5)),
    (-83.001, 7.355, None),  # 15
    (254.149, 7.21, (1.7725, 49.6)),
    (-39.577, 1.1, (1.84666, 23.8)),
    (-60.083, 16.479, None),
    (-412.223, 4.304, (1.84666, 23.8)),
    (-59.324, 1.6, (1.48749, 70.3)),  # 20
    (87.613, 8.473, None),
    (-37.483, 1.6, (1.834, 37.2)),
    (-96.128, 9.101276, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -4.16377e-06, 1.34984e-10, -2.63295e-12, 2.51738e-15),
    21: (0.0, -3.27383e-06, -4.18982e-09, 2.10935e-12, -1.03143e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12800889B2/example-1")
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
