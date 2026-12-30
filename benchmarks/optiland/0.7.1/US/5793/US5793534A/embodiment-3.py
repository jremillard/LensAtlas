"""Zoom lens, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (7.3238, 8.9902, 6.517),
    2: (1.0, 1.4935, 35.367),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-53.2781649861, 0.0002242320729734, -3.550688514092e-06, 6.18455124583e-08, -5.402275794954e-10),
    15: (-4.107735282, -6.44580748054e-05, 5.146262421728e-08, 3.599939226604e-10, 9.369256125103e-13),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-1700.958, 1.5, 1.69968),  # 1
        (22.085, 1.94, None),
        (31.806, 3.09, 1.84666),
        (-529.687, d4, None),
        (24.852, 4.5, 1.58913),  # 5
        (-12.191, 2.46, 1.8061),
        (32.887, 1.5, None),
        (INF, 1.38, None),
        (-40.56, 1.16, 1.80518),
        (-68.71, 0.13, None),  # 10
        (-62.244, 1.49, 1.702),
        (-19.435, 0.52, None),
        (90.203, 2.0, 1.84666),
        (30.681, 4.97, 1.72916),
        (-19.461, d15, None),  # 15
        (-64.563, 2.5, 1.84666),
        (-26.336, 0.77, None),
        (-67.388, 1.5, 1.8045),
        (53.23, 6.07, None),
        (-14.13, 1.56, 1.8042),  # 20
        (-43.836, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793534A/embodiment-3")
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
print(json.dumps(out))
