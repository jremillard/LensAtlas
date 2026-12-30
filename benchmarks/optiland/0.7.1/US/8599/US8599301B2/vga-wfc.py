"""Camera lens for extended depth of focus, base lens, 1.6 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.081  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, -0.01707, 0.2018, -0.2489, 0.6095, -0.3912),
    2: (0.0, 0.0, -1.103, 0.1747, 0.5534, -4.64),
    3: (0.0, 0.3551, -2.624, -5.929, 30.3, -63.79),
    4: (0.0, 0.8519, -0.9265, -1.117, -1.843, -54.39),
    5: (0.0, 0.0, 1.063, 11.11, -73.31, 109.1),
    6: (0.0, 0.0, -7.291, 39.95, -106.0, 116.4),
    7: (0.0, 0.5467, -0.608, -3.59, 10.31, -7.759),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8531869, 0.2778449, 1.37),  # 1
    (0.7026177, 0.4992371, 1.62),
    (0.5827148, 0.1476905, 1.37),
    (1.07797, 0.3685015, 1.62),
    (2.012126, 0.6051814, 1.37),  # 5
    (-0.93657, 0.1480326, 1.62),
    (4.371518, 0.2153112, 1.37),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599301B2/vga-wfc")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
