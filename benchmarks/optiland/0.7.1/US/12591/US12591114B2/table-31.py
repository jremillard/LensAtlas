"""US12591114B2/table-31: camera lens, 9 elements, 14.464 mm, f/1.645. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14.464 / 1.645
HALF_FIELD = 17.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-19.6921, 1.9977, (1.63, 35.7)),  # 1
    (50.7814, 1.3, None),
    (19.3855, 3.6768, (1.68, 31.1)),
    (58.8745, 0.3124, None),
    (INF, 0.3301, None),  # 5: stop
    (14.2056, 4.9617, (1.44, 95.1)),
    (-14.2056, 0.1, None),
    (10.3555, 3.4962, (1.59, 61.2)),
    (36.5383, 0.005, (1.54, 56.1)),
    (36.5383, 0.9, (1.69, 31.2)),  # 10
    (8.5607, 0.005, (1.54, 56.1)),
    (8.5607, 3.5422, (1.69, 53.3)),
    (11.6616, 1.9201, None),
    (-115.0595, 3.0458, (1.68, 31.1)),
    (18.1402, 1.0, None),  # 15
    (INF, 0.55, (1.52, 64.2)),
    (INF, 1.5534, None),
    (INF, 0.5, (1.52, 64.2)),
    (INF, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-2.1907, -8.0339e-05, -4.2526e-06, 1.1678e-09, 1.8612e-09, -7.1812e-12, -2.7891e-12, 6.1277e-14),
    4: (-112.563, 5.3348e-05, -4.375e-06, 5.9617e-08, -1.3891e-09, 1.021e-10, -2.5134e-12, 2.5355e-14),
    14: (111.7484, -1.9511e-03, 1.1417e-05, -2.7185e-06, 1.474e-07, 9.2394e-10, -4.525e-10, 1.1557e-11),
    15: (3.8345, -1.1148e-03, -9.145e-06, 4.8271e-06, -4.7667e-07, 2.39e-08, -5.2999e-10, 2.9502e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591114B2/table-31")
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
# From surface 15, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[14:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
