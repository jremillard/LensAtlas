"""Zoom lens, 17 elements, 14.4 to 23.3 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.72  # no value depends on it

POSITIONS = {  # d7, d13, d17, d26, d31
    1: (22.3946, 5.3794, 4.7709, 2.8531, 0.5),
    2: (11.102, 5.665, 3.2409, 3.5619, 5.5016),
    3: (6.8926, 5.5441, 2.617, 3.8286, 8.0722),
    4: (1.5, 5.7924, 1.4986, 4.1689, 12.9278),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.22269e-06, 2.29849e-08, -3.24259e-11, 2.63839e-14, -1.1616e-17, 2.1674e-21),
    2: (-1.0, -9.13167e-07, -9.42128e-09, 8.71937e-11, 1.90838e-13, -1.1957e-15, 1.2675e-18),
    4: (1.0, 4.11958e-06, 9.92408e-09, 1.20069e-11, -2.46956e-13, 1.4144e-15, -2.3099e-18),
    31: (0.0, 1.54778e-05, -8.95438e-09, 3.82731e-10, -2.13552e-12, 4.7864e-15, 0.0),
}  # fmt: skip


def rows(d7, d13, d17, d26, d31):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (73.3719, 3.2, 1.58887),  # 1
        (14.5908, 13.6216, None),
        (63.8356, 2.0, 1.860999),
        (30.0096, 10.9163, None),
        (-50.1332, 2.7239, 1.433848),  # 5
        (36.7661, 5.9645, 1.8061),
        (-2583.8501, d7, None),
        (INF, 0.0, None),
        (98.983, 3.3713, 1.72825),
        (-69.3563, 0.2, None),  # 10
        (45.8254, 4.565, 1.69895),
        (-44.1835, 1.2, 1.963),
        (51.6189, d13, None),
        (INF, 0.0, None),
        (22.9396, 1.2004, 1.834),  # 15
        (16.5758, 5.1257, 1.48749),
        (159.7987, d17, None),
        (INF, 3.836, None),
        (-72.2635, 1.2, 1.83481),
        (32.7563, 4.3411, 1.49782),  # 20
        (-55.5942, 0.2082, None),
        (37.2299, 3.8685, 1.7495),
        (-97.4255, 0.9285, None),
        (29.0556, 1.243, 1.834),
        (18.1863, 5.7887, 1.49782),  # 25
        (-93.6887, d26, None),
        (-61.0712, 1.2008, 1.953747),
        (18.9225, 5.7947, 1.6727),
        (-118.9626, 2.9252, None),
        (-46.6184, 1.3, 1.860999),  # 30
        (-43.1724, d31, None),
        (INF, 18.4181, None),
        (INF, 1.6, 1.5168),
        (INF, 1.107, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12000998B2/example-10")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
