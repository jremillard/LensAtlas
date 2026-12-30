"""US6791629B2: projection television lens, 71.446 mm, F/1.25, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d12
    1: (609.1, 25.247, 0.001456),
    2: (638.48, 24.977, 0.0025459),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.1919e-06, -2.0822e-09, -1.6166e-12, 2.3016e-15, -8.4967e-19, 9.2699e-23),
    2: (0.0, 1.2041e-08, -3.0791e-09, 2.2114e-13, 1.0685e-15, -2.9072e-19, -1.0694e-23),
    7: (0.0, -1.2221e-06, 6.425e-10, -4.6001e-12, 5.7333e-15, -3.6797e-18, -1.6723e-22),
    8: (0.0, 1.1519e-06, -3.1235e-09, 5.3427e-12, -6.8128e-15, 5.1321e-18, -2.5124e-21),
    9: (0.0, -1.2127e-06, 1.4555e-08, -3.38e-11, 4.3653e-14, -2.7959e-17, 7.4638e-21),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (50.3339, 5.0, 1.49378),  # 1
        (53.0103, 24.84693, None),
        (INF, 2.0, None),
        (59.6426, 19.0, 1.59141),
        (-192.5244, 11.61157, None),  # 5
        (INF, 8.0, None),
        (481.8461, 7.0, 1.49378),
        (-104.5012, d8, None),
        (-34.6426, 4.0, 1.49378),
        (-40.0, 8.0, 1.426),  # 10
        (INF, 14.1, 1.56),
        (-350.0, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791629B2/table-3")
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
