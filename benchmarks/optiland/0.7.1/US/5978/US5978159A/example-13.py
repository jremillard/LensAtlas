"""Simple camera lens with a diffractive surface, 36.1 mm, F/8, example 13. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00089798, -4.1523e-05, 4.5065e-06, -5.8311e-07),
    3: (0.0, -0.0011345, -8.8333e-06, -4.1509e-06, -8.4669e-08),
    7: (0.0, -0.00028189, -2.7086e-05, 1.4981e-06, -9.505e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.0, None),  # 1
    (6.35269, 1.3937, 1.6727),
    (4.916, 1.8, None),
    (-30.98742, 0.0, 1001.0),
    (-30.98563, 0.1, 1.52288),  # 5
    (-30.98563, 1.83346, 1.60311),
    (-9.42965, 35.68, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978159A/example-13")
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
