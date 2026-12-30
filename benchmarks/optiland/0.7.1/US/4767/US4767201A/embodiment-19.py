"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    4: (0.725325, -0.00131967, 0.0, 1.7411e-06, 1.34599e-07, -1.34157e-09, -8.89012e-11, -1.89352e-12, -3.00895e-14, -4.23323e-16),
    7: (-0.0466942, -0.00579375, 0.0, 2.65155e-06, 1.40033e-07, -5.6191e-09, -2.07345e-10, -4.54632e-12, -8.25215e-14, -1.34896e-15),
    8: (-1.34941, 0.00408619, 0.0, -5.98342e-06, -1.1139e-07, -2.73571e-09, -1.87242e-11, -7.72103e-12, 8.06903e-14, 1.21083e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.548, 8.19, 1.60311),  # 1
    (52.055, 3.34, None),
    (-84.113, 2.0, 1.84666),
    (53.641, 3.01, None),
    (45.062, 7.35, 1.63636),  # 5
    (-53.161, 25.98, None),
    (-16.964, 2.67, 1.492),
    (-19.364, 41.49, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-19")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
