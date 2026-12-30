"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (46.036429, 1.03407e-07, -2.301e-12, -3.88917e-17, 1.30263e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (809.71244, 16.07, 1.49154),  # 1
    (809.71734, 0.99, None),
    (220.68091, 17.06, 1.6968),
    (965.56137, 0.2, None),
    (1033.03613, 5.08, 1.61293),  # 5
    (59.85684, 18.67, None),
    (162.7627, 4.49, 1.63854),
    (61.41639, 104.66, None),
    (256.85666, 30.0, 1.80518),
    (-177.35439, 1.63, None),  # 10
    (INF, 67.56, None),
    (-123.58094, 12.08, 1.80518),
    (73.62199, 22.25, 1.72916),
    (-99.09597, 0.2, None),
    (858.68817, 22.98, 1.6968),  # 15
    (-212.31665, 0.2, None),
    (199.27482, 21.65, 1.6968),
    (INF, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.56278, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-22")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
