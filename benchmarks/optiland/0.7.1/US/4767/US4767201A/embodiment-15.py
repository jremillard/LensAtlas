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
    1: (0.316046, 0.0060329, -1.84034e-05, 7.06936e-06, -1.28109e-07, 1.02274e-08, 1.41472e-10, -4.26684e-12, -2.6369e-13, -8.49444e-15),
    3: (-0.219536, -0.000930227, 0.0, 5.16582e-07, 6.96729e-11, 7.65852e-10, 2.47858e-11, 5.05066e-13, 0.0, 1.25172e-16),
    8: (-0.280651, -0.00632976, -2.44603e-05, -8.09074e-06, 7.85866e-09, -7.82262e-09, -3.42867e-10, -3.4096e-11, -3.57922e-13, -1.26223e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.501, 5.71, 1.51633),  # 1
    (69.875, 2.86, None),
    (-72.993, 1.43, 1.80518),
    (113.934, 5.38, None),
    (57.428, 3.43, 1.62004),  # 5
    (-59.075, 18.8, None),
    (-15.114, 2.28, 1.6968),
    (-31.924, 52.12, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-15")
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
