"""Zoom lens, 21 elements, 19 to 90 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 0.95  # no value depends on it

POSITIONS = {  # d15, d22, d23, d25, d30
    1: (0.96, 30.43, 9.15, 24.43, 1.76),
    2: (19.15, 12.24, 11.95, 13.27, 10.13),
    3: (29.68, 1.7, 1.71, 2.02, 31.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (6.63182, 8.41422e-08, 4.0532e-11, -6.76543e-13),
    16: (0.0, 2.77839e-07, -1.12528e-09, -1.24698e-12),
    25: (0.0, 6.24439e-06, 6.92935e-10, 1.01985e-12),
}  # fmt: skip


def rows(d15, d22, d23, d25, d30):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (104.521, 2.7, 1.7725),  # 1
        (30.315, 14.58, None),
        (-63.571, 1.98, 1.7725),
        (199.025, 3.89, None),
        (74.494, 3.29, 1.89286),  # 5
        (115.023, 2.02, None),
        (116.955, 7.83, 1.62041),
        (-78.664, 0.2, None),
        (81.511, 1.89, 1.85478),
        (36.329, 6.64, 1.497),  # 10
        (331.011, 3.24, None),
        (115.367, 4.63, 1.59522),
        (-164.145, 0.18, None),
        (63.769, 4.6, 1.76385),
        (875.792, d15, None),  # 15
        (184.662, 1.26, 1.883),
        (25.638, 3.57, None),
        (-158.203, 1.08, 1.59522),
        (28.243, 3.98, 1.85478),
        (-926.47, 3.0, None),  # 20
        (-40.093, 1.08, 1.76385),
        (-458.726, d22, None),
        (INF, d23, None),
        (37.25, 4.66, 1.59522),
        (133.331, d25, None),  # 25
        (118.893, 5.48, 1.497),
        (-53.6, 0.18, None),
        (40.924, 1.49, 2.001),
        (26.603, 4.13, 1.497),
        (116.235, d30, None),  # 30
        (40.142, 2.87, 1.95906),
        (95.191, 1.49, 2.00069),
        (33.561, 4.2, None),
        (-770.312, 3.44, 1.48749),
        (-41.561, 0.18, None),  # 35
        (395.833, 6.22, 1.497),
        (-24.801, 1.68, 1.95375),
        (-124.306, 45.29, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12529866B2/embodiment-4")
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
