"""Camera lens, 7 elements, 33.53 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -6.83768e-06, -5.74184e-09, 1.37624e-11, 0.0, 0.0),
    4: (0.0, 3.56356e-06, -8.14309e-09, 1.8014e-11, 0.0, 0.0),
    12: (0.0, -0.000177536, 7.5291e-07, -2.20433e-09, 3.38511e-12, -1.40735e-15),
    13: (0.0, -0.000129198, 4.72083e-07, -9.75986e-10, 1.04486e-12, -4.30655e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-34.075, 2.7, 1.65412),  # 1
    (113.073, 1.07, None),
    (36.667, 9.04, 1.85135),
    (-47.289, 6.97, None),
    (INF, -0.44, None),  # 5
    (44.314, 7.13, 1.7725),
    (-43.91, 1.24, 1.95906),
    (50.551, 3.25, None),
    (986.796, 1.33, 1.51742),
    (30.657, 10.58, 1.95375),  # 10
    (-91.045, 12.06, None),
    (-35.618, 3.25, 1.5311),
    (62.751, 2.14, None),
    (INF, 1.35, 1.51633),
    (INF, 0.29, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12742911B2/example-2")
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
