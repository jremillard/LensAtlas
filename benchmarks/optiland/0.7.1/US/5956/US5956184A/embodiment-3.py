"""Zoom lens, 21 elements, 29 to 294 mm, f/3.6 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d24, d37
    1: (0.7772, 32.21311, 12.05045, 16.78082, 48.70476),
    2: (19.6451, 18.83239, 13.42225, 12.66543, 73.39708),
    3: (67.97123, 7.58883, 22.69289, 4.0099, 114.68785),
    4: (93.10784, 1.06078, 26.68005, 2.15122, 120.52279),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (3.31, 2.6566e-06, 1.268e-06, 1.5633e-07, 5.9634e-10, -1.2483e-10, -1.0046e-11, 0.0, 4.7232e-14),
}  # fmt: skip


def rows(d5, d14, d20, d24, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (133.2866, 2.0, 1.834),  # 1
        (77.6222, 9.0, 1.49782),
        (874.2148, 0.1, None),
        (89.2363, 7.5, 1.49782),
        (1121.9882, d5, None),  # 5
        (80.048, 1.7, 1.772789),
        (19.9619, 8.5, None),
        (-48.5813, 1.5, 1.772789),
        (53.2226, 2.6311, None),
        (42.4853, 6.0, 1.69911),  # 10
        (-36.8847, 1.2, None),
        (-24.9674, 1.4, 1.840421),
        (-195.7426, 2.0, 1.69911),
        (-77.0037, d14, None),
        (INF, 2.0, None),  # 15
        (166.9274, 4.5, 1.5168),
        (-46.5029, 0.1, None),
        (39.188, 5.5, 1.48749),
        (-72.7124, 1.7, 1.834),
        (260.1685, d20, None),  # 20
        (-59.2193, 3.0, 1.648311),
        (-37.6253, 0.5, None),
        (-31.8723, 1.6, 1.603001),
        (-207.9433, d24, None),
        (-322.6723, 1.8, 1.834),  # 25
        (56.5865, 7.0, 1.48749),
        (-41.5345, 0.1, None),
        (42.6552, 8.0, 1.60311),
        (-69.8327, 0.1, None),
        (73.8394, 7.0, 1.48749),  # 30
        (-49.7852, 2.0, 1.834),
        (330.3786, 2.0, None),
        (-186.4539, 1.8, 1.840421),
        (71.9768, 5.0, None),
        (220.6859, 9.0, 1.648311),  # 35
        (-23.5808, 1.7, 1.840421),
        (-103.6532, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956184A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
