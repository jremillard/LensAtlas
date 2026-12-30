"""Headset eyepiece, 3 elements, 18.17 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.91  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.24483, -1.3939e-05, 2.3663e-09, -3.1998e-10, -1.0722e-12, 5.0972e-15, 4.5081e-18, -8.9487e-20),
    3: (0.03644, -1.3675e-05, -7.181e-08, -3.7038e-10, -1.2803e-12, -2.4952e-15, -8.4687e-18, 1.2044e-20),
    4: (-0.053088, -3.8894e-06, -8.5553e-09, -2.5552e-11, 4.4043e-13, -1.4351e-16, -6.0146e-18, 6.266e-20),
    5: (-63.63, -8.0253e-06, -2.6639e-08, 4.126e-11, 4.1232e-13, 9.0535e-16, 4.0754e-19, -8.9767e-23),
    10: (-1.2456, 5.976e-06, 1.2082e-08, -1.1398e-11, 8.5732e-13, -4.6428e-16, -4.7947e-17, 2.7543e-19),
    16: (-1.2456, 5.976e-06, 1.2082e-08, -1.1398e-11, 8.5732e-13, -4.6428e-16, -4.7947e-17, 2.7543e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (16.833, 4.979, 1.544),
    (17.373, 1.204, None),
    (24.044, 4.664, 1.544),
    (102.772, 2.0, None),  # 5
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),
    (INF, 5.784, 1.544),
    (-66.43, -5.784, "mirror"),  # 10
    (INF, -0.1, 1.533),
    (INF, -0.1, 1.533),
    (INF, 0.1, "mirror"),
    (INF, 0.1, 1.533),
    (INF, 5.784, 1.544),  # 15
    (-66.43, 4.87, None),
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12411334B2/embodiment-5")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
