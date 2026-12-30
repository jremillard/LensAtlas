"""Camera lens, 4 elements, 7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-6.1406894, -0.01842411, 0.001430406, -6.253182e-05, -2.576304e-07, -2.119445e-07),
    8: (-17.3437272, 0.01787683, -0.005224963, 0.0003504123, 3.626451e-06, -1.939507e-06),
    9: (-7.0182006, 0.01992966, -0.004456463, 0.0001046913, 4.122121e-05, -3.233493e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (INF, 0.2, None),
    (6.187, 2.0, 1.834),
    (-4.758, 1.0, 1.84666),
    (46.913, 1.48, None),  # 5
    (-3.161, 1.68, 1.50914),
    (-3.096, 0.26, None),
    (4.125, 1.67, 1.50914),
    (4.218, 1.0, None),
    (INF, 0.5, 1.5168),  # 10
    (INF, 1.105, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985306B2/embodiment-2")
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
