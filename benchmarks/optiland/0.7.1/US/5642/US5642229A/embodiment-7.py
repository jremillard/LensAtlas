"""Projection lens for a television tube, 143.3 mm, F/1.09. Optiland 0.7.1.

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
DISTANCE = 2989.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (30.0, 3.242e-08, -5.14e-12, -4.496e-16, 6.297e-20),
    4: (7.2295, 1.316e-07, -3.861e-12, 9.098e-18, -2.147e-20),
    7: (-2.7705, -1.888e-08, -2.249e-13, -6.435e-15, 1.093e-18),
    8: (30.0, -1.362e-07, 2.673e-13, -3.031e-15, 8.687e-19),
    9: (0.5962, -8.033e-07, 1.569e-10, -1.92e-13, 5.442e-17),
    10: (-30.0, -6.749e-07, 1.316e-10, -1.97e-13, 5.54e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (150.014, 15.39, 1.5891),  # 1
    (293.83, 10.0, None),
    (1053.622, 7.5, 1.492),
    (245.079, 61.148, None),
    (142.628, 30.0, 1.5891),  # 5
    (-467.168, 2.188, None),
    (229.095, 14.0, 1.492),
    (-99332.211, 57.974, None),
    (184.337, 11.499, 1.492),
    (598.515, 25.0, None),  # 10
    (-67.887, 4.3, 1.62),
    (INF, 11.0, 1.3997),
    (INF, 11.0, 1.5374),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642229A/embodiment-7")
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
