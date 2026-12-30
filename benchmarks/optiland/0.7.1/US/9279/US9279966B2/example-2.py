"""Zoom lens, 24 elements, 19.633 to 87.954 mm, f/2.75 to 2.76. Optiland 0.7.1.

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
    1: (1.0, 7.473, 40.321, 17.449),
    2: (40.176, 6.719, 6.031, 13.317),
    3: (56.302, 2.682, 6.172, 1.088),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, 1.3565271e-06, 1.7091877e-10, 4.1825266e-13, -3.2678034e-16, 3.1319654e-19, -8.463513e-23, -5.3860547e-26, 6.2352236e-29, -1.7075764e-33),
    13: (0.0, -4.8062787e-07, 4.1828606e-12, -2.1721884e-13, 3.5378952e-16, -4.2827382e-19, 2.394218e-22, 8.5180638e-26, -2.0027412e-28, 8.0675452e-32),
}  # fmt: skip


def rows(d14, d18, d21, d24):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (87.7265, 2.65, 1.7725),  # 1
        (39.4475, 19.796, None),
        (259.8532, 7.679, 1.5725),
        (INF, 13.558, None),
        (-62.9961, 2.1, 1.816),  # 5
        (INF, 4.148, 1.76182),
        (-167.4099, 1.0, None),
        (182.7134, 2.5, 1.80809),
        (96.285, 11.263, 1.43875),
        (-120.7442, 8.461, None),  # 10
        (84.8265, 12.981, 1.43875),
        (-105.7606, 0.15, None),
        (104.3261, 5.789, 1.72916),
        (INF, d14, None),
        (73.2706, 1.1, 2.0033),  # 15
        (30.7124, 6.08, None),
        (-62.5157, 1.0, 1.72916),
        (51.9463, d18, None),
        (71.43, 5.423, 1.6398),
        (-45.834, 1.01, 1.497),  # 20
        (-98.0512, d21, None),
        (-36.7033, 1.0, 1.59522),
        (49.012, 4.1, 1.84139),
        (-206.8689, d24, None),
        (INF, 1.648, None),  # 25
        (134.929, 2.951, 1.8),
        (-134.929, 0.1, None),
        (31.266, 9.999, 1.497),
        (-31.266, 1.2, 1.883),
        (166.422, 5.563, None),  # 30
        (110.0345, 5.16, 1.6968),
        (-42.7584, 0.3, None),
        (25.2737, 3.321, 1.58913),
        (49.515, 1.0, 1.78472),
        (18.2974, 0.998, None),  # 35
        (22.136, 8.917, 1.497),
        (-22.136, 1.0, 1.90366),
        (40.9045, 9.912, None),
        (-168.2973, 1.01, 1.51742),
        (46.539, 4.553, 1.80518),  # 40
        (-92.179, 0.0, None),
        (INF, 2.3, 1.51633),
        (INF, 35.194, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9279966B2/example-2")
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
