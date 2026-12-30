"""Zoom lens, 8 elements, 39.145 to 121.275 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (1.132, 8.214, 20.716, 7.0),
    2: (18.467, 2.633, 9.873, 26.34),
    3: (28.882, 1.982, 1.626, 59.655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (56.746, -0.0002683, 1.343e-06, -2.187e-08, 1.125e-10),
    11: (-57.59, -6.78e-05, 6.62e-08, 7.68e-09, -4.916e-11),
    15: (1.086, -4.82e-06, -7.351e-09, 1.812e-10, -3.18e-13),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (28.187, 1.1, 1.67087),  # 1
        (20.775, 1.4, None),
        (20.786, 3.74, 1.51379),
        (81.03, d4, None),
        (88.447, 0.8, 1.83699),  # 5
        (12.093, 0.174, None),
        (12.313, 3.241, 1.8284),
        (43.605, d8, None),
        (INF, 3.185, None),
        (-59.963, 2.278, 1.80773),  # 10
        (38.406, 0.1, None),
        (46.833, 6.96, 1.64422),
        (-12.937, d13, None),
        (-41.763, 3.284, 1.84666),
        (-25.331, 2.635, None),  # 15
        (-17.159, 1.5, 1.70868),
        (192.364, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687401A/table-6")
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
