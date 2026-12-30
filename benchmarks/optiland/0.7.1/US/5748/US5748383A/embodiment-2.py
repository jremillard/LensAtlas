"""Zoom lens, 12 elements, 30.909 to 147.793 mm, f/4.29 to 11.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d12, d17, d23
    1: (0.6059, 7.9183, 3.5538, 17.904, 7.4449),
    2: (10.328, 4.9246, 3.318, 9.958, 27.82497),
    3: (18.3581, 3.0855, 3.2536, 4.6131, 56.29368),
    4: (25.6688, 1.8177, 5.2106, 1.8177, 68.46858),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.41981e-05, 3.35268e-07, -1.70549e-08, 1.57922e-10),
    17: (0.0, 4.25633e-05, 1.4173e-07, -2.1656e-09, -5.1087e-11),
}  # fmt: skip


def rows(d3, d9, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (39.7793, 5.4529, 1.48749),  # 1
        (-57.2345, 1.3329, 1.84666),
        (-125.1163, d3, None),
        (-195.941, 0.9694, 1.8042),
        (13.2476, 4.2412, None),  # 5
        (18.8668, 3.8776, 1.71736),
        (-49.1158, 1.2118, None),
        (-37.2068, 0.9694, 1.835),
        (88.7773, d9, None),
        (329.7999, 1.8176, 1.62041),  # 10
        (-23.9894, 1.2118, None),
        (INF, d12, None),
        (-16.446, 3.0294, 1.48749),
        (-16.2558, 0.9694, 1.84666),
        (-36.9396, 0.1212, None),  # 15
        (41.2706, 2.4235, 1.5168),
        (-15.1786, d17, None),
        (-41.3062, 3.0221, 1.80518),
        (-23.3882, 1.2214, None),
        (-101.1149, 1.2118, 1.8042),  # 20
        (717.9226, 5.4529, None),
        (-15.5913, 1.4541, 1.835),
        (-100.8166, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5748383A/embodiment-2")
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
