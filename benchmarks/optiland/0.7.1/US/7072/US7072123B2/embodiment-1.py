"""Camera lens, 3 elements, 100 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, 4.92991e-06, -7.83187e-08, 2.50919e-10, 1.31058e-11, -6.81459e-14, -2.74598e-15, -3.66954e-18, 1.00611e-18, 2.59926e-21, -3.39517e-22, 3.52483e-24, -1.12132e-26),
    4: (0.0, 0.0, -1.21244e-07, 0.0, 1.22558e-10, 0.0, -7.11993e-14, 0.0, 2.0364e-17, 0.0, -2.85987e-21, 0.0, 1.53995e-25),
    5: (0.0, 2.01572e-05, -4.01059e-07, -4.68207e-10, 8.91352e-11, 1.46585e-13, -1.40465e-14, -3.21433e-17, 1.06408e-18, 1.49572e-20, -1.98647e-22, 2.03867e-25, 2.59759e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (52.941, 25.8, 1.50842),  # 1
    (131.128, 7.57, None),
    (INF, 13.18, None),
    (-26.712, 25.23, 1.50842),
    (-33.867, 2.24, None),  # 5
    (133.027, 42.06, 1.7725),
    (INF, 14.02, None),
    (INF, 14.02, 1.51872),
    (INF, 33.85, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7072123B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["f1"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
print(json.dumps(out))
