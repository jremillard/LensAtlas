"""Zoom lens, 11 elements, 39.14 to 184.96 mm, f/3.88 to 11.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d15, d21
    1: (1.52, 3.1879, 4.4121, 19.4714, 7.977869),
    2: (13.6352, 4.4593, 3.1407, 11.429, 29.077368),
    3: (22.0308, 5.5276, 2.0724, 6.9182, 53.542454),
    4: (28.3806, 6.3333, 1.2667, 3.9639, 77.696217),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 2.4652e-05, 6.3844e-08, -5.8082e-10),
}  # fmt: skip


def rows(d3, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (69.1339, 4.307, 1.48749),  # 1
        (-41.1481, 1.393, 1.84666),
        (-68.2191, d3, None),
        (-47.9179, 1.013, 1.835),
        (21.56, 0.887, None),  # 5
        (19.7334, 3.42, 1.76182),
        (-74.3293, d7, None),
        (-21.2735, 1.013, 1.6516),
        (190.949, d9, None),
        (INF, 1.773, None),  # 10
        (37.1797, 3.8, 1.48749),
        (-14.3026, 1.013, 1.84666),
        (-25.2207, 0.633, None),
        (59.8053, 2.533, 1.5145),
        (-25.4068, d15, None),  # 15
        (-128.2557, 3.42, 1.7552),
        (-27.1041, 0.613, None),
        (-55.9699, 1.267, 1.8042),
        (126.6667, 6.623, None),
        (-15.1206, 1.52, 1.8042),  # 20
        (-67.9965, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5946145A/embodiment-3")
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
