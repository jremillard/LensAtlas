"""Wide-angle lens, 6 elements, 2.29 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.928194

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (48.4136, 0.036648, -0.01142, 0.0024459, -0.00036015, 3.4882e-05, -1.9916e-06, 5.0634e-08),
    2: (-0.9064, 0.05756, -0.0043207, 0.0029357, -0.011083, 0.0083687, -0.0027774, 0.00033477),
    3: (1.5701, -0.025488, 0.0039815, -0.022218, 0.022837, -0.013766, 0.004339, -0.00051695),
    4: (78.3389, -0.048753, 0.027327, 0.035053, -0.082758, 0.08083, 0.044334, -0.050192),
    6: (1.6406, -0.048903, 0.11787, -0.53847, 1.8671, -3.7221, 3.9164, -1.6643),
    7: (-22.4277, -0.17489, -0.13541, 0.685, -1.7048, 2.6892, -2.3072, 0.84095),
    8: (-23.5058, -0.2691, -0.30374, 1.0561, -2.0244, 2.9032, -2.4448, 0.84417),
    9: (-80.0, 0.037238, -0.60207, 1.2622, -1.2869, 0.77502, -0.26672, 0.04063),
    10: (-80.0, 0.10823, -0.56014, 1.0285, -1.0275, 0.59355, -0.18701, 0.024996),
    11: (1.5013, -0.072099, 0.10239, -0.09726, 0.058491, -0.020926, 0.0037068, -0.00016582),
    12: (-5.8927, -0.052145, -0.075267, 0.0596, -0.028112, 0.0076559, -0.0010233, 5.1371e-05),
    13: (-2.1212, -0.10884, 0.037677, -0.0090734, 0.0014607, -0.00015076, 8.9319e-06, -2.3499e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-23.2536, 0.6673, 1.54),  # 1
    (1.9314, 1.1113, None),
    (4.4042, 1.5621, 1.65),
    (10.2825, 0.1936, None),
    (INF, -0.0927, None),  # 5
    (2.0467, 0.8786, 1.55),
    (-3.3915, 0.1777, None),
    (-3.4929, 0.3978, 1.67),
    (-87.9765, 0.038, None),
    (21.4894, 0.9356, 1.55),  # 10
    (-3.0188, 0.7038, None),
    (1.4886, 0.5923, 1.54),
    (1.0991, 0.7247, None),
    (INF, 0.21, 1.52),
    (INF, 0.4, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11719912B2/table-7")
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
lens = build(ROWS, angle=65.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
