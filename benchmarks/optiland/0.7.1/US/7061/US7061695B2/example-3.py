"""Camera lens, 3 elements, 5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1708289, 0.0, 0.0, 0.0, 0.0),
    2: (6.591053, 0.097584476, -0.41616868, 1.1126273, -0.87165891),
    6: (-8.262373, 0.0021889224, -0.00028440338, 5.8408327e-05, -2.3654137e-05),
    7: (0.0, 0.0047131521, -0.002428327, 0.00027429091, -2.4515189e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.376075, 1.2964, 1.53),  # 1
    (2.472313, 0.2841, None),
    (INF, 0.5129, None),
    (-1.421446, 0.7083, 1.59),
    (-3.015075, 0.0929, None),  # 5
    (3.89411, 1.8301, 1.53),
    (-100.1805, 0.8372, None),
    (INF, 0.406, 1.517),
    (INF, 0.025, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061695B2/example-3")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
