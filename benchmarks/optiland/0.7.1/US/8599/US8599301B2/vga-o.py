"""Camera lens on a curved detector, 1.5 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.0, 0.2251, -0.4312, 0.6812, -0.02185),
    2: (0.0, 0.0, -1.058, 0.3286, 0.5144, -5.988),
    3: (0.0, 0.4507, -2.593, -6.754, 30.26, -61.12),
    4: (0.0, 0.8961, -1.116, -1.168, -0.6283, -51.1),
    5: (0.0, 0.0, 1.013, 11.46, -68.49, 104.9),
    6: (0.0, 0.0, -7.726, 39.23, -105.7, 121.0),
    7: (0.0, 0.5406, -0.4182, -3.808, 10.73, -8.11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.87115, 0.2628, 1.37),  # 1
    (0.69471, 0.49072, 1.62),
    (0.59367, 0.09297, 1.37),
    (1.07164, 0.3541, 1.62),
    (1.8602, 0.68, 1.37),  # 5
    (-1.1947, 0.14803, 1.62),
    (43.6942, 0.19416, 1.37),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599301B2/vga-o")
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
print(json.dumps(out))
