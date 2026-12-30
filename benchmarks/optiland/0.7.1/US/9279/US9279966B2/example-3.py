"""Zoom lens, 24 elements, 19.619 to 87.893 mm, f/2.75 to 2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.98  # no value depends on it

POSITIONS = {  # d14, d18, d21, d24
    1: (1.0, 6.384, 39.153, 18.058),
    2: (39.511, 5.545, 5.598, 13.94),
    3: (55.306, 1.795, 6.448, 1.045),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, 1.13397451e-06, 4.24718352e-10, -2.41800065e-14, 1.70863436e-17, -2.39771473e-19, 8.8527147e-22, -8.20573666e-25, 2.23759744e-28, 3.1760751e-32),
    13: (0.0, -5.04670144e-07, -5.77245203e-11, -1.54165754e-13, 3.51772564e-16, -4.57941659e-19, 2.45816824e-22, 1.01596368e-25, -2.04573824e-28, 7.7292781e-32),
    15: (0.0, -6.69679656e-07, 3.54568637e-09, -2.15386107e-11, 3.91878439e-14, 1.13279437e-17, -7.06078849e-20, -8.62489621e-24, 1.18045106e-25, -8.16369237e-28),
}  # fmt: skip


def rows(d14, d18, d21, d24):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (81.8911, 2.65, 1.7725),  # 1
        (39.8915, 22.863, None),
        (525.1702, 6.044, 1.5725),
        (INF, 12.733, None),
        (-62.0749, 2.1, 1.816),  # 5
        (INF, 4.719, 1.76182),
        (-141.4003, 1.0, None),
        (170.8462, 2.5, 1.80809),
        (92.0108, 11.18, 1.43875),
        (-131.5114, 8.942, None),  # 10
        (87.751, 12.337, 1.43875),
        (-112.741, 0.15, None),
        (100.5681, 6.761, 1.6516),
        (-765.6939, d14, None),
        (67.3314, 2.1, 2.001),  # 15
        (26.4302, 6.719, None),
        (-56.4625, 1.0, 1.804),
        (94.5645, d18, None),
        (76.395, 5.25, 1.68893),
        (-46.7669, 1.01, 1.497),  # 20
        (-106.2961, d21, None),
        (-36.2098, 1.0, 1.59522),
        (53.4047, 3.915, 1.84139),
        (-184.5948, d24, None),
        (INF, 1.38, None),  # 25
        (141.2707, 2.82, 1.8),
        (-141.2707, 0.1, None),
        (31.1616, 9.958, 1.497),
        (-31.1616, 1.2, 1.883),
        (199.5864, 5.402, None),  # 30
        (92.2688, 5.23, 1.6968),
        (-44.8336, 0.3, None),
        (25.4212, 2.732, 1.58913),
        (39.3458, 1.0, 1.78472),
        (18.2157, 0.884, None),  # 35
        (21.7832, 10.043, 1.497),
        (-21.7832, 1.0, 1.90366),
        (37.3385, 12.025, None),
        (-350.487, 1.01, 1.51742),
        (47.0193, 4.444, 1.80518),  # 40
        (-109.5815, 0.0, None),
        (INF, 2.3, 1.51633),
        (INF, 31.764, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9279966B2/example-3")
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
