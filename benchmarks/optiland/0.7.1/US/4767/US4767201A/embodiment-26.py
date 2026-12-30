"""Camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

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
    5: (-0.41343, 0.000307639, 0.0, -4.38729e-06, -3.04057e-08, -2.37276e-10, 4.0277e-12, 1.18648e-13, 2.04293e-15, 2.92834e-17),
    9: (-0.100301, -0.0017427, 0.0, -9.05943e-07, -4.6877e-08, -5.32538e-10, -2.9427e-12, 2.18312e-14, 0.0, 1.86221e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.558, 8.5, 1.62041),  # 1
    (50.521, 3.23, None),
    (-86.49, 1.67, 1.84666),
    (46.162, 0.77, None),
    (56.176, 3.33, 1.492),  # 5
    (93.231, 0.33, None),
    (61.338, 5.83, 1.69895),
    (-54.756, 21.96, None),
    (-15.432, 3.0, 1.492),
    (-22.849, 45.1, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-26")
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
