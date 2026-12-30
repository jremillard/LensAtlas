"""Retrofocus wide-angle lens, 15 elements, 14.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.07336e-05, 5.38038e-09, -1.98246e-11, 3.65339e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (42.889, 3.1, 1.6968),  # 1
    (26.161, 11.55, None),
    (61.567, 5.83, 1.493),
    (57.577, 0.15, None),
    (30.956, 1.7, 1.6968),  # 5
    (16.443, 5.75, None),
    (32.978, 1.3, 1.7725),
    (16.486, 5.95, None),
    (357.247, 1.5, 1.6968),
    (12.444, 10.4, 1.60342),  # 10
    (-55.993, 2.53, None),
    (INF, 1.8, 1.51633),
    (INF, 0.7, None),
    (49.441, 5.6, 1.51742),
    (-12.228, 1.5, 1.6968),  # 15
    (-14.588, 1.08, None),
    (-13.862, 0.9, 1.7725),
    (-25.881, 1.7, None),
    (136.4, 9.65, 1.68893),
    (-21.198, 1.9, 1.59551),  # 20
    (54.226, 0.69, None),
    (-160.011, 0.8, 1.92286),
    (28.566, 5.53, 1.48749),
    (-17.829, 0.1, None),
    (277.71, 2.63, 1.804),  # 25
    (-43.605, 36.1, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310222A/embodiment-7")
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
