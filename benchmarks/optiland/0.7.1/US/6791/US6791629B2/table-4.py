"""US6791629B2: projection television lens, 66.686 mm, F/1.25, table 4. Optiland 0.7.1.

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
    1: (555.75, 23.315, -0.00048092),
    2: (595.56, 22.965, -0.00057864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.6519e-06, -2.2063e-09, -1.5806e-12, 2.3455e-15, -8.3472e-19, 7.4111e-23),
    2: (0.0, -2.8153e-07, -3.0635e-09, 3.062e-13, 1.0863e-15, -2.78e-19, 1.3038e-23),
    7: (0.0, -3.7496e-06, 5.0056e-10, -6.186e-12, 3.8274e-15, -2.3407e-18, 2.4054e-21),
    8: (0.0, -5.189e-07, -3.7034e-09, 3.8532e-12, -6.4432e-15, 5.6659e-18, -1.2687e-21),
    9: (0.0, -1.807e-06, 1.3298e-08, -2.7646e-11, 3.8134e-14, -2.7761e-17, 9.0371e-21),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (48.2818, 5.0, 1.49378),  # 1
        (50.6927, 17.81595, None),
        (INF, 7.5, None),
        (54.153, 19.0, 1.59143),
        (-184.8429, 9.65566, None),  # 5
        (INF, 6.2, None),
        (-1368.4931, 8.0, 1.49378),
        (-74.3722, d8, None),
        (-32.2393, 4.0, 1.49378),
        (-38.0, 8.0, 1.42602),  # 10
        (INF, 14.1, 1.56),
        (-350.0, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791629B2/table-4")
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
