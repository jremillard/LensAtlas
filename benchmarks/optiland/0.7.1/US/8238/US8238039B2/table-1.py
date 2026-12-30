"""Zoom lens, 18 elements, 18.5 to 131 mm, f/3.39 to 5.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d25, d32
    1: (2.07, 26.242, 6.25, 37.966307),
    2: (38.567, 8.138, 2.232, 62.989608),
    3: (49.422, 1.8, 1.45, 79.536466),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.6735e-05, -3.763e-08, 8.6489e-11, -4.9847e-14),
    21: (4.9254, 2.8656e-05, 5.9168e-09, 4.5711e-10, 0.0),
    26: (-27.7202, -1.2248e-05, -2.8012e-08, -1.9749e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (132.7091, 2.0, 1.84666),  # 1
        (69.0393, 7.6047, 1.48749),
        (-613.451, 0.1, None),
        (58.5782, 6.034, 1.658441),
        (211.3695, d5, None),  # 5
        (277.8767, 0.15, 1.55389),
        (133.7106, 1.2, 1.816),
        (14.4529, 6.684, None),
        (-36.6145, 1.0, 1.816),
        (55.0282, 0.1, None),  # 10
        (35.0, 3.9063, 1.84666),
        (-37.5947, 1.0681, None),
        (-22.3441, 1.0, 1.788),
        (-56.4883, d14, None),
        (INF, 0.5, None),  # 15
        (38.9611, 2.7439, 1.516798),
        (-45.5432, 0.1, None),
        (24.9617, 3.4225, 1.497),
        (-36.3323, 1.0, 1.85026),
        (-313.2423, 3.0, None),  # 20
        (-34.6816, 0.1, 1.55389),
        (-35.1754, 1.0, 1.5168),
        (36.6948, 1.5591, 1.755199),
        (52.5702, 1.5, None),
        (INF, d25, None),  # 25
        (55.855, 3.901, 1.51612),
        (-27.9232, 0.5, None),
        (500.0, 3.3875, 1.563839),
        (-26.2504, 1.3, 1.834),
        (46.2587, 0.8872, None),  # 30
        (110.0, 3.2902, 1.658441),
        (-38.6328, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8238039B2/table-1")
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
