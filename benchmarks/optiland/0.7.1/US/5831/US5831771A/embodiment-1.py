"""Zoom lens, 21 elements, 8.7535 to 125 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d8, d16, d19, d39
    1: (0.83, 47.65, 5.03, 2.0238),
    2: (34.45, 9.13, 9.94, 2.0238),
    3: (45.55, 3.5, 4.46, 2.0238),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 1.6949e-07, -7.4565e-12, 8.9183e-15),
    11: (0.0, 8.0949e-06, -4.4929e-08, 4.649e-10),
}  # fmt: skip


def rows(d8, d16, d19, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (-521.85, 1.9, 1.84666),  # 1
        (171.883, 2.8, None),
        (249.002, 9.4, 1.43388),
        (-129.198, 5.2, None),
        (88.089, 8.7, 1.49782),  # 5
        (-865.713, 0.1, None),
        (62.166, 7.4, 1.7481),
        (264.621, d8, None),
        (102.764, 0.9, 1.90265),
        (14.019, 5.5, None),  # 10
        (-44.791, 0.9, 1.7481),
        (36.904, 0.1, None),
        (23.008, 6.2, 1.6175),
        (-13.647, 0.9, 1.80411),
        (125.945, 2.4, 1.86074),  # 15
        (-122.5, d16, None),
        (-24.915, 0.9, 1.7481),
        (54.347, 2.7, 1.86074),
        (-400.129, d19, None),
        (-68.073, 3.6, 1.4645),  # 20
        (-27.589, 0.1, None),
        (52.987, 5.4, 1.48749),
        (-88.727, 0.1, None),
        (65.278, 7.1, 1.50137),
        (-39.536, 1.2, 1.86994),  # 25
        (-175.382, 36.3, None),
        (45.758, 6.0, 1.4645),
        (-56.878, 0.7, None),
        (-71.071, 1.0, 1.86994),
        (32.743, 7.3, 1.48749),  # 30
        (-42.526, 0.1, None),
        (157.576, 5.4, 1.53172),
        (-29.546, 1.0, 1.86994),
        (-130.985, 0.1, None),
        (29.193, 4.4, 1.48749),  # 35
        (396.495, 10.0, None),
        (INF, 30.0, 1.60342),
        (INF, 16.2, 1.5168),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831771A/embodiment-1")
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
