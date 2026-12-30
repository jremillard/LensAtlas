"""Headset eyepiece, 3 elements, 19.82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.99  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.7435, 6.4634e-05, -6.9913e-07, 4.9207e-09, -1.8438e-11, -1.5556e-13, 5.1182e-16, 1.8205e-18, 5.3367e-20, -4.1168e-22),
    3: (90.0, -3.0925e-05, -3.6771e-07, 1.9661e-09, -9.7058e-12, -6.4398e-14, 6.8206e-17, 2.2308e-18, 5.4754e-21, -7.8393e-23),
    9: (0.0, 5.0297e-06, 1.2349e-08, 1.5945e-10, -1.0803e-12, 2.0297e-15, 2.9897e-17, -1.3317e-19, 0.0, 0.0),
    17: (0.0, 5.0297e-06, 1.2349e-08, 1.5945e-10, -1.0803e-12, 2.0297e-15, 2.9897e-17, -1.3317e-19, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (24.606, 6.704, 1.544),
    (126.414, 4.096, None),
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),  # 5
    (INF, 0.1, 1.533),
    (INF, 2.0, 1.645),
    (62.105, 4.662, 1.544),
    (-71.153, -4.662, "mirror"),
    (62.105, -2.0, 1.645),  # 10
    (INF, -0.1, 1.533),
    (INF, -0.1, 1.533),
    (INF, 0.1, "mirror"),
    (INF, 0.1, 1.533),
    (INF, 2.0, 1.645),  # 15
    (62.105, 4.662, 1.544),
    (-71.153, 6.038, None),
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12411334B2/embodiment-2")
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
