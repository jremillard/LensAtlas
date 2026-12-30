"""Camera lens, 7 elements, 35.91 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -7.6176e-05, -5.2215e-08, -4.1896e-09, 4.7502e-13),
    5: (0.0, -7.5876e-05, -5.2454e-08, -4.2425e-09, 5.0437e-12),
    9: (0.0, 8.3111e-05, 1.129e-07, -6.7559e-11, 5.8465e-12),
    11: (0.0, -6.8949e-05, 1.9512e-07, -4.615e-10, 4.9411e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.662, 5.02, 2.001),  # 1
    (212.406, 0.9, 1.89286),
    (15.827, 1.67, None),
    (61.177, 1.9, 1.85135),
    (1125.069, 0.67, None),  # 5
    (INF, 8.33, None),
    (-13.016, 0.9, 1.72825),
    (-242.788, 6.46, 1.85135),
    (-14.291, 0.15, None),
    (344.603, 6.81, 1.83481),  # 10
    (-86.277, 1.0, None),
    (-38.941, 1.63, 1.64769),
    (-152.656, 15.044217, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10983315B2/example-5")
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
