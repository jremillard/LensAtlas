"""Telephoto lens, 7 elements, 30.9 mm, f/4.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 7.11395

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.73713, 3.7293e-05, -1.3205e-07, -7.7546e-08, -6.5428e-09, -4.9707e-10, -3.133e-11, -2.2801e-12, -2.11e-13, -2.0935e-14),
    5: (-3.2661, 0.00014393, -1.4905e-06, -1.1906e-07, -1.0727e-08, -1.0273e-09, -8.8556e-11, -6.2404e-12, -3.1669e-13, 6.5628e-15),
    6: (-85.696, -0.00024483, 8.9417e-06, 3.3652e-08, -3.468e-10, -3.0278e-11, 1.1227e-11, 5.6861e-13, -5.7758e-14, -5.5717e-14),
    7: (0.37327, -0.00044303, 5.7595e-06, -4.7682e-08, 3.054e-08, 2.0416e-09, 1.6373e-10, -7.6874e-13, -6.5107e-13, -1.8042e-13),
    8: (0.41164, -0.00038384, 6.445e-06, -2.24e-07, 1.8331e-07, 2.7228e-08, 4.7133e-09, 6.7809e-10, -2.1905e-11, -3.7065e-14),
    9: (16.691, -0.00053971, 3.3824e-05, -4.9844e-07, -6.5114e-07, -7.766e-08, 1.0802e-09, 1.1701e-09, 1.3155e-11, 4.0034e-13),
    10: (85.47, -0.00043757, -1.8003e-05, -3.2489e-06, -1.0682e-06, -4.4061e-07, 1.1319e-09, 2.7078e-10, 1.9693e-12, 2.8994e-13),
    11: (0.19797, -0.00073405, 3.2494e-06, -1.6481e-05, -6.052e-06, 4.7899e-08, 1.1422e-09, 1.4173e-10, -1.8858e-12, -6.3273e-12),
    12: (-1.1343, -0.0014005, 2.9837e-06, -5.6275e-06, -7.4176e-06, -3.8499e-08, -3.2227e-10, 3.0022e-11, 7.0949e-12, 1.5073e-12),
    13: (-33.05, -0.00031549, -8.3033e-05, -3.4249e-05, 1.8621e-06, -6.5323e-08, -2.5094e-09, -2.1357e-10, 8.8699e-12, 5.0403e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 5.5, 1.723),  # 1
    (INF, 5.5, 1.723),
    (INF, 3.0, None),
    (8.74, 1.548, 1.534),
    (-31.09, 0.213, None),  # 5
    (140.84, 0.8, 1.615),
    (11.25, 9.35, None),
    (7.26, 1.098, 1.671),
    (19.87, 0.3, None),
    (32.05, 1.181, 1.615),  # 10
    (4.39, 0.249, None),
    (7.27, 0.869, 1.546),
    (13.12, 11.763, None),
    (INF, 0.11, 1.519),
    (INF, 0.719, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12228699B2/table-1")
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
lens = build(ROWS, angle=5.825)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
