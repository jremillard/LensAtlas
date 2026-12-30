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
    3: (0.0, 0.00276615, 0.0, -8.32861e-07, -1.79476e-07, 3.47366e-09, 1.43781e-10, 3.2882e-12, 6.56684e-14, 1.26333e-15),
    8: (-1.19788, 0.00101475, -5.21808e-06, -5.16207e-06, -2.10519e-07, 7.04564e-10, 4.91285e-11, -1.0879e-11, -1.40019e-13, -7.23875e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.48, 8.33, 1.60311),  # 1
    (55.83, 3.24, None),
    (-54.325, 1.62, 1.84666),
    (101.538, 3.64, None),
    (73.231, 6.33, 1.62004),  # 5
    (-46.972, 21.79, None),
    (-17.212, 2.59, 1.51633),
    (-28.395, 45.95, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-17")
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
