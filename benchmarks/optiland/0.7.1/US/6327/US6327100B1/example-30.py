"""Zoom lens, 11 elements, 38.9 to 201.579 mm, f/4.8 to 15.627. Optiland 0.7.1.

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

POSITIONS = {  # d2, d5, d7, d10, d13, d15, d21
    1: (1.27, 2.0, 0.9, 2.99882, 0.15081, 10.03359, 7.116),
    2: (2.89033, 1.63, 2.73016, 1.44677, 0.1, 7.68677, 27.103),
    3: (0.77, 19.05125, 0.88, 13.21403, 0.42017, 0.55, 53.165),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.8379e-05, -3.4837e-07, 7.4622e-09, -1.0236e-10),
    5: (0.0, -5.6224e-05, -2.4072e-07, 5.206e-09, -6.5536e-11),
    6: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    9: (0.0, -2.6617e-05, 1.199e-08, 1.5381e-08, -3.7377e-10),
    13: (0.0, 6.9157e-05, 1.7878e-06, 1.9695e-09, 9.1711e-10),
    15: (0.0, 3.0974e-07, -9.7504e-07, -8.0093e-09, -4.7999e-12),
    16: (0.0, 0.00024183, 8.31e-07, -2.0799e-08, 1.6817e-10),
    19: (0.0, -9.273e-06, 8.2199e-07, -1.4913e-08, 7.4949e-11),
    20: (0.0, -5.6465e-05, 2.4101e-07, -6.8726e-09, 4.5832e-11),
}  # fmt: skip


def rows(d2, d5, d7, d10, d13, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (16.5678, 1.05, 1.58144),  # 1
        (22.9631, d2, None),
        (-216.5376, 2.05, 1.497),
        (-11.5136, 0.5, 1.801),
        (-24.921, d5, None),  # 5
        (-17.6659, 0.9, 1.7725),
        (-88.9985, d7, None),
        (INF, 0.6, None),
        (62.6527, 1.45, 1.69895),
        (-19.3662, d10, None),  # 10
        (-21.532, 0.65, 1.788),
        (11.5159, 2.25, 1.497),
        (-19.2137, d13, None),
        (27.5724, 4.1, 1.497),
        (-11.62, d15, None),  # 15
        (-11.5986, 0.73, 1.7725),
        (39.7469, 0.05, None),
        (46.2208, 3.45, 1.72151),
        (-23.2175, 3.77, None),
        (-11.2583, 0.55, 1.788),  # 20
        (-35.667, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-30")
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
