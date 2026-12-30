"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.88. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d14, d20, d26, d30
    1: (1.4667, 8.3049, 46.0314, 39.5925, 3.8441, 38.002246),
    2: (26.7287, 8.3049, 21.9738, 11.1567, 12.4549, 57.827945),
    3: (47.6556, 11.1757, 8.9055, 3.4583, 6.77, 71.212026),
    4: (55.0299, 13.9284, 1.75, 1.6, 3.6349, 76.205709),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-8.8623, 4.611e-07, -4.1866e-10, 1.2514e-12, -9.731e-16),
    21: (1.877, -3.2424e-06, -1.7925e-09, 1.0193e-12, -4.6187e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (198.2709, 1.5, 1.84666),  # 1
        (89.8483, 1.0, None),
        (88.6175, 10.8, 1.603),
        (-340.0238, 0.1, None),
        (73.7095, 5.2, 1.713),  # 5
        (153.6693, d6, None),
        (277.6968, 1.2, 1.79668),
        (34.1275, 7.4, None),
        (-162.7658, 0.9, 1.7725),
        (38.8612, 5.3, 1.84666),  # 10
        (INF, d11, None),
        (-46.0766, 1.0, 1.6516),
        (90.6302, 2.8, 1.84666),
        (1186.52, d14, None),
        (INF, 0.72, None),  # 15
        (-321.4315, 2.25, 1.59318),
        (-98.7415, 0.1, None),
        (61.1386, 9.2, 1.59318),
        (-42.5094, 1.0, 1.834),
        (-296.1661, d20, None),  # 20
        (85.1944, 12.15, 1.713),
        (-112.0244, 2.6, None),
        (66.9878, 12.0, 1.49782),
        (-47.2487, 0.1, None),
        (-116.3858, 6.3, 1.834),  # 25
        (34.2324, d26, None),
        (125.4407, 4.95, 1.70154),
        (-72.224, 3.1, None),
        (-43.6389, 1.0, 1.835),
        (-64.4054, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6055114A/example-13")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
