"""Projection lens for a television tube, 135 mm, F/1.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2878.186  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-14.6331, -9.583e-08, 2.12e-11, -2.145e-15, 3.558e-20),
    4: (4.2858, -8.683e-08, 4.186e-11, -3.158e-15, 3.689e-19),
    7: (15.3319, -2.185e-07, 7.732e-12, -6.048e-15, 1.182e-18),
    8: (29.1043, -3.261e-07, 7.763e-12, 5.587e-16, 1.636e-18),
    9: (-8.6605, -7.521e-07, -4.867e-11, -9.721e-14, 1.868e-17),
    10: (-30.0, -5.062e-07, -1.386e-10, -5.274e-14, 9.794e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (142.981, 13.314, 1.5891),  # 1
    (274.345, 5.267, None),
    (267.111, 7.831, 1.492),
    (192.922, 47.464, None),
    (131.218, 27.155, 1.5891),  # 5
    (-209.889, 3.0, None),
    (-357.802, 14.206, 1.492),
    (-360.643, 39.541, None),
    (283.699, 12.0, 1.492),
    (-1821.315, 31.22, None),  # 10
    (-62.887, 3.0, 1.62),
    (INF, 11.0, 1.3997),
    (INF, 11.0, 1.5374),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642229A/embodiment-11")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f0_over_f1"] = None  # this program cannot calculate it
out["f2_over_f45"] = None  # this program cannot calculate it
print(json.dumps(out))
