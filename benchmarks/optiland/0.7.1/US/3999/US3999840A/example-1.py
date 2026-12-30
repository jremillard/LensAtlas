"""Camera lens, 12 elements, 14.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.5235e-06, -9.7912e-10, 2.0882e-13, 2.6494e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (258.129, 5.0, 1.60311),  # 1
    (29.288, 22.654, None),
    (78.025, 2.5, 1.7725),
    (24.556, 12.425, None),
    (43.108, 7.0, 1.72151),  # 5
    (-78.363, 8.744, 1.62041),
    (INF, 1.5, None),
    (INF, 1.8, 1.51633),
    (INF, 0.5, None),
    (24.566, 1.5, 1.7725),  # 10
    (13.65, 1.5, None),
    (18.165, 14.64, 1.48749),
    (-19.156, 3.0, None),
    (-18.533, 2.5, 1.62041),
    (15.852, 3.0, 1.72151),  # 15
    (-303.071, 1.0, None),
    (-33.465, 1.0, 1.92286),
    (29.201, 7.0, 1.48749),
    (-15.924, 0.1, None),
    (82.105, 5.8, 1.7725),  # 20
    (-35.13, 36.497, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3999840A/example-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
