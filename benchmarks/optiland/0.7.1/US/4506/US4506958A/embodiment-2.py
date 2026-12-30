"""Zoom lens, 15 elements, 36.22 to 101.307 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d14, d28
    1: (1.531, 6.82, 10.418, 49.4769),
    2: (16.459, 1.522, 7.707, 57.39644),
    3: (27.537, 0.25, 0.6, 65.84659),
}


def rows(d5, d13, d14, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (325.502, 2.5, 1.81379),  # 1
        (50.724, 9.0, 1.51633),
        (-85.321, 0.1, None),
        (35.934, 5.2, 1.834),
        (56.505, d5, None),  # 5
        (65.784, 1.5, 1.834),
        (16.446, 3.2, None),
        (-93.764, 3.6, 1.48749),
        (-44.124, 1.0, 1.83481),
        (-77.685, 2.8, None),  # 10
        (-18.935, 1.0, 1.66259),
        (27.1, 3.0, 1.83481),
        (-45.231, d13, None),
        (INF, d14, None),
        (28.716, 5.14, 1.48749),  # 15
        (-161.54, 2.3, None),
        (558.626, 3.3, 1.56873),
        (-64.622, 0.11, None),
        (92.049, 3.0, 1.63306),
        (-137.918, 4.25, None),  # 20
        (-24.097, 2.0, 1.82889),
        (-42.366, 0.2, None),
        (100.979, 8.16, 1.83641),
        (30.921, 3.47, None),
        (345.629, 4.0, 1.62026),  # 25
        (-56.495, 0.1, None),
        (63.594, 5.08, 1.56873),
        (-291.508, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4506958A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["f_g1"] = None  # this program cannot calculate it
out["f_g2"] = None  # this program cannot calculate it
out["f_g3"] = None  # this program cannot calculate it
print(json.dumps(out))
