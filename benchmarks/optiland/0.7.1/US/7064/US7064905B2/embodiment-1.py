"""Camera lens, 3 elements, 5.94 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-5.14753, -0.08479031, 0.013803811, 0.0011833418, 0.00076464016, -0.00026368256),
    5: (-1.0, 0.0023608628, -0.0023379751, 0.0016716167, 2.6270882e-06, 5.4206846e-06),
    6: (20.93088, -0.022186825, 0.005820376, -0.00068162648, -6.5539776e-06, -1.6562157e-07),
    7: (-8.679559, -0.017670503, 0.0017253962, -0.00011611251, 2.479807e-06, 3.8244286e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (2.707, 1.05, 1.48749),
    (52.63, 1.277, None),
    (-2.149, 1.396, 1.50914),
    (-1.396, 0.1, None),  # 5
    (-19.224, 2.012, 1.58385),
    (2.968, 0.85, None),
    (INF, 0.5, 1.5168),
    (INF, 0.71, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7064905B2/embodiment-1")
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
