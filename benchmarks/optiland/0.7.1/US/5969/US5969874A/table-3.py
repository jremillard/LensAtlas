"""Long projection lens for a liquid crystal or mirror panel, 384-385 mm, F/5.75, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d11
    1: (2444.74, 18.713, 300.266),
    2: (4280.01, 17.672, 267.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.1374e-07, -1.5369e-11, -4.0794e-15, -8.8952e-19, -1.4217e-22, -5.0944e-26),
    2: (0.0, -4.3679e-09, 7.7379e-11, -2.1796e-14, 8.2862e-18, -8.2641e-22, -2.2717e-26),
    4: (0.0, -8.2574e-08, -4.9966e-11, -3.7277e-16, -3.8757e-18, 1.2593e-21, 4.3922e-26),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (90.4208, 24.54543, 1.49354),  # 1
        (175.8292, 15.09344, None),
        (-359.8547, 9.81817, 1.59495),
        (159.2121, d4, None),
        (137.6614, 20.45452, 1.51872),  # 5
        (-123.2003, 7.44364, None),
        (INF, 45.18737, None),
        (-60.7926, 4.09091, 1.64128),
        (-172.5408, 0.40909, None),
        (-119.8987, 8.18181, 1.62408),  # 10
        (-84.5813, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969874A/table-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
