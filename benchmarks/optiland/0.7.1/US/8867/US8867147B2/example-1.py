"""US8867147B2/example-1: wide-angle lens, 14 elements, 18.4 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 18.4 / 1.84

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-0.8923, 6.43851e-06, -1.03467e-08, 7.31449e-11, -1.76329e-13),
    4: (-1.5549, 1.92571e-05, 2.19908e-08, -5.95114e-11, 5.24054e-13),
    24: (-191.0565, -7.21005e-06, -2.58492e-08, 3.51696e-11, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.119, 2.5, (1.6779, 55.34)),  # 1
    (15.5, 12.56, None),
    (55.93, 2.0, (1.741, 52.64)),
    (25.916, 10.96, None),
    (-41.336, 2.0, (1.49782, 82.52)),  # 5
    (42.788, 0.1, None),
    (39.3, 6.64, (1.8044, 39.58)),
    (-166.812, 1.51, None),
    (42.931, 2.0, (1.83481, 42.71)),
    (20, 8.75, (1.62374, 47.04)),  # 10
    (-81.122, 0.1, None),
    (169.295, 3.24, (1.5168, 64.1)),
    (314.929, 4.14, None),
    (INF, 5.67, None),  # 14: stop
    (-43.335, 1.0, (1.83481, 42.72)),  # 15
    (293.607, 0.1, None),
    (43.567, 4.62, (1.57099, 50.8)),
    (118.468, 0.1, None),
    (33.408, 1.0, (1.77279, 49.45)),
    (20, 10.42, (1.49782, 82.52)),  # 20
    (-161.758, 1.57, None),
    (35.268, 9.59, (1.49782, 82.52)),
    (-38.947, 0.1, None),
    (157.428, 1.0, (1.8061, 40.92)),
    (20, 8.77, (1.58913, 61.13)),  # 25
    (-520.433, 40.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8867147B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
