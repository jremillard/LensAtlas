"""Wide-angle lens, 11 elements, 18.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.87  # no value depends on it

POSITIONS = {  # object distance, d8, d13
    1: (INF, 11.008, 5.129),
    2: (162.54, 11.88, 4.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, 2.062e-05, -1.995e-08, 2.183e-11, -1.578e-12),
    20: (0.0, 4.094e-05, 1.944e-07, -5.076e-11, 0.0),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (29.837, 1.3, 1.7725),  # 1
        (15.535, 5.71, None),
        (29.104, 2.0, 1.804),
        (13.057, 4.791, None),
        (36.364, 3.365, 1.64769),  # 5
        (858.474, 0.2, None),
        (60.861, 1.3, 1.72916),
        (16.808, d8, None),
        (29.511, 7.0, 1.62004),
        (-30.656, 1.5, 1.804),  # 10
        (154.715, 0.2, None),
        (24.439, 5.0, 1.51742),
        (-43.006, d13, None),
        (37.763, 4.507, 1.48749),
        (-16.566, 1.4, 1.84666),  # 15
        (-38.135, 4.298, None),
        (-313.64, 1.3, 1.834),
        (23.702, 0.157, None),
        (26.234, 3.434, 1.58636),
        (-42.308, 36.399402, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6687061B2/embodiment-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
