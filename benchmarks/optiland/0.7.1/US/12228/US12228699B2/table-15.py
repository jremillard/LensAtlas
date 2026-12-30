"""Telephoto lens, 6 elements, 30.2572 mm, f/4.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 6.4846

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.45851, 0.00016197, -1.3302e-05, 9.3018e-06, -2.5759e-06, 4.4664e-07, -4.8902e-08, 3.2784e-09, -1.2214e-10, 1.9039e-12),
    5: (-7.2969, 0.00010675, 1.7175e-08, 2.8333e-07, 2.7246e-08, 1.3522e-09, 3.4755e-11, -7.2615e-12, -8.811e-13, 2.4131e-13),
    6: (95.275, -0.00019204, 1.1886e-05, 1.8576e-07, 1.1572e-08, 1.4384e-09, 1.7096e-10, 1.8615e-11, 1.0129e-12, -8.8327e-14),
    7: (0.15026, -0.00054117, -3.3702e-06, -5.5843e-07, 3.7729e-08, 4.9881e-09, 2.9567e-10, -3.6637e-11, -1.1475e-11, -1.192e-12),
    8: (0.37259, -0.00040155, 1.3906e-05, -3.5388e-07, -9.3184e-08, -7.1301e-09, -3.7241e-10, 8.4723e-11, 2.0133e-11, 2.9317e-12),
    9: (-62.261, 8.0371e-06, 6.7874e-05, -1.6802e-06, -4.5978e-07, 1.5795e-08, 1.1918e-08, -1.5972e-09, 1.3615e-10, -1.4094e-11),
    10: (-0.14428, 3.1219e-07, 2.7201e-07, -1.2504e-07, -3.3656e-08, -6.1921e-09, -1.13e-09, -1.6761e-10, -3.7593e-11, -9.1302e-12),
    11: (0.42961, -0.00059891, 1.4246e-05, -3.1392e-06, -5.645e-07, -1.5658e-07, -3.6195e-08, 3.9954e-09, 1.3527e-09, 3.3116e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 5.5, 1.723),  # 1
    (INF, 5.5, 1.723),
    (INF, 3.0, None),
    (5.99, 2.018, 1.546),
    (-35.82, 0.1, None),  # 5
    (-73.8, 1.205, 1.646),
    (4.92, 1.725, None),
    (5.44, 1.797, 1.668),
    (-24.16, 0.12, None),
    (86.7, 0.509, 1.641),  # 10
    (5.1, 1.56, None),
    (INF, 0.11, 1.519),
    (INF, 18.668, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12228699B2/table-15")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=5.935)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
