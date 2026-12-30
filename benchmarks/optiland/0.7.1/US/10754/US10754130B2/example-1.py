"""Zoom lens, 13 elements, 1 to 32.844 mm, f/3.51 to 7.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d23, d27
    1: (0.15801, 5.98317, 0.63102, 2.10126, 0.191906),
    2: (5.32566, 1.77271, 3.60864, 1.3341, 0.191941),
    3: (9.14383, 0.38375, 3.37272, 3.23919, 0.191988),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-0.6215, 0.000281952, 0.0),
    16: (0.0, 0.0171338, -0.00318963),
    24: (4.0998, 0.000889882, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (19.71912, 0.21445, 1.801),  # 1
        (7.61617, 0.83521, 1.497),
        (-51.61073, 0.02258, None),
        (8.12988, 0.58691, 1.603),
        (136.27818, d5, None),  # 5
        (29.81441, 0.11287, 1.788),
        (1.46108, 0.79007, None),
        (-3.21279, 0.12415, 1.903658),
        (14.58795, 0.02257, None),
        (3.53665, 0.58691, 1.92286),  # 10
        (-3.53643, 0.07111, None),
        (-2.52745, 0.12415, 1.8044),
        (129.75512, d13, None),
        (INF, 0.15801, None),
        (1.65103, 0.49661, 1.497103),  # 15
        (-5.88131, 0.02257, None),
        (1.75951, 0.49661, 1.53172),
        (-1316.98524, 0.09029, 1.910822),
        (1.36799, 0.14673, None),
        (3.69061, 0.38375, 1.497),  # 20
        (-3.69039, d21, None),
        (3.21095, 0.13544, 1.497),
        (1.4624, d23, None),
        (3.02088, 0.49661, 1.5311),
        (-10.85897, 0.13544, None),  # 25
        (INF, 0.16027, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10754130B2/example-1")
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
