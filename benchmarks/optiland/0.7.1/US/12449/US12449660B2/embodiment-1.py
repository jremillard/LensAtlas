"""Headset eyepiece, 3 elements, 25.45 to 24.34 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d17
    1: (4.73, 1.273),
    2: (0.3, 5.703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (6.4506, -7.7525e-05, 1.0226e-06, -1.0507e-08, 7.1622e-11, -2.9981e-13, 6.9916e-16, -6.7398e-19),
    3: (-24.258, -8.0096e-05, 4.7232e-07, -1.6122e-09, -3.9444e-12, 6.6104e-14, -2.546e-16, 3.6511e-19),
    9: (-21.561, 2.399e-07, -3.2009e-09, 3.7419e-13, 9.4705e-15, -7.5134e-18, -2.402e-20, 2.8501e-23),
    17: (-21.561, 2.399e-07, -3.2009e-09, 3.7419e-13, 9.4705e-15, -7.5134e-18, -2.402e-20, 2.8501e-23),
}  # fmt: skip


def rows(d3, d17):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 12.0, None),  # 1
        (68.053, 5.395, 1.544),
        (-148.198, d3, None),
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),  # 5
        (INF, 0.1, 1.533),
        (INF, 2.841, 1.645),
        (84.418, 9.226, 1.544),
        (-89.958, -9.226, "mirror"),
        (84.418, -2.841, 1.645),  # 10
        (INF, -0.1, 1.533),
        (INF, -0.1, 1.533),
        (INF, 0.1, "mirror"),
        (INF, 0.1, 1.533),
        (INF, 2.841, 1.645),  # 15
        (84.418, 9.226, 1.544),
        (-89.958, d17, None),
        (INF, 0.1, 1.533),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449660B2/embodiment-1")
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
