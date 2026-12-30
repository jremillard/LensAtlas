"""Headset eyepiece, 5 elements, 25.42 to 24.04 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d22
    1: (5.845, 0.57),
    2: (0.5, 5.915),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -4.0082e-05, 2.9631e-07, -3.0455e-09, 1.8852e-11, -7.3407e-14, 1.57e-16, -1.3465e-19),
    3: (1.3242, -5.3827e-05, 1.069e-06, -7.6409e-09, 2.3987e-11, -2.7515e-14, 0.0, 0.0),
    4: (-0.099328, -7.7335e-05, 1.3451e-06, -9.0194e-09, 2.8909e-11, -3.3947e-14, -2.2088e-17, 6.2136e-20),
    5: (0.0, -6.9716e-05, 5.2013e-07, -2.9477e-09, 1.0134e-11, -1.9021e-14, 9.262e-18, 1.8312e-20),
    11: (-13.307, -2.4581e-05, 3.9578e-08, -4.3587e-11, 1.5074e-14, 0.0, 0.0, 0.0),
    12: (-21.991, -9.8415e-07, 1.8569e-10, -4.948e-12, 2.7655e-14, -7.8498e-17, 1.026e-19, -5.1703e-23),
    13: (-13.307, -2.4581e-05, 3.9578e-08, -4.3587e-11, 1.5074e-14, 0.0, 0.0, 0.0),
    21: (-13.307, -2.4581e-05, 3.9578e-08, -4.3587e-11, 1.5074e-14, 0.0, 0.0, 0.0),
    22: (-21.991, -9.8415e-07, 1.8569e-10, -4.948e-12, 2.7655e-14, -7.8498e-17, 1.026e-19, -5.1703e-23),
}  # fmt: skip


def rows(d5, d22):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 12.0, None),  # 1
        (84.681, 4.112, 1.545),
        (-40.94, 0.46, None),
        (-43.228, 2.979, 1.657),
        (-87.131, d5, None),  # 5
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),
        (INF, 1.8, 1.657),
        (-402.954, 7.904, 1.545),  # 10
        (-63.736, 2.0, 1.657),
        (-93.761, -2.0, "mirror"),
        (-63.736, -7.904, 1.545),
        (-402.954, -1.8, 1.657),
        (INF, -0.1, 1.533),  # 15
        (INF, -0.1, 1.533),
        (INF, 0.1, "mirror"),
        (INF, 0.1, 1.533),
        (INF, 1.8, 1.657),
        (-402.954, 7.904, 1.545),  # 20
        (-63.736, 2.0, 1.657),
        (-93.761, d22, None),
        (INF, 0.1, 1.533),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449660B2/embodiment-8")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
