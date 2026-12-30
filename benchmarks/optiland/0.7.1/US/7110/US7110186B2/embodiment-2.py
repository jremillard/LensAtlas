"""Zoom lens, 10 elements, 5.15 to 14.58 mm, f/3.57 to 4.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d24
    1: (0.8, 5.956, 7.12, 1.0, 0.99),
    2: (4.059, 2.695, 4.489, 3.631, 0.99),
    3: (6.256, 0.5, 1.5, 6.62, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000123023, 6.47597e-06, -2.73536e-07, 7.3189e-09),
    6: (0.0, -5.43948e-05, 7.15252e-06, -3.12731e-07, 7.97487e-09),
    12: (0.0, -0.000210634, -1.33435e-06, 2.40134e-07, -7.34445e-09),
    15: (0.0, -0.000135241, 9.37743e-06, -4.47298e-07, 2.77759e-08),
}  # fmt: skip


def rows(d6, d11, d14, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (16.818, 0.9, 1.93323),  # 1
        (6.891, 3.032, None),
        (INF, 10.0, 1.83962),
        (INF, 0.2, None),
        (20.194, 2.227, 1.77173),  # 5
        (-14.309, d6, None),
        (28.146, 0.5, 1.88815),
        (6.851, 1.067, None),
        (-10.025, 0.45, 1.6998),
        (6.776, 0.996, 1.85505),  # 10
        (23.912, d11, None),
        (11.819, 1.349, 1.81081),
        (-71.148, 1.0, None),
        (INF, d14, None),
        (13.23, 2.787, 1.58547),  # 15
        (-5.025, 0.6, 1.85505),
        (-9.281, d17, None),
        (19.92, 0.5, 1.83932),
        (4.91, 2.279, 1.48914),
        (-400.0, 6.752, None),  # 20
        (INF, 1.1, 1.51872),
        (INF, 1.12, None),
        (INF, 0.5, 1.51872),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110186B2/embodiment-2")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
