"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 21. Optiland 0.7.1.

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
    1: (43.136111, 1.08317e-07, -2.82015e-12, -2.40621e-17, 3.74139e-21),
    2: (-6.226369, 6.60407e-10, -1.18567e-13, -3.8626e-18, 1.55721e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (817.8637, 23.95, 1.49154),  # 1
    (1132.0553, 0.99, None),
    (342.82557, 17.0, 1.6968),
    (3105.23658, 0.22, None),
    (4134.01653, 6.0, 1.61293),  # 5
    (58.61559, 16.88, None),
    (139.01296, 5.0, 1.63854),
    (65.3502, 104.43, None),
    (339.98114, 30.0, 1.80518),
    (-155.67589, 8.11, None),  # 10
    (INF, 64.91, None),
    (-135.31259, 19.58, 1.80518),
    (77.61582, 23.0, 1.72916),
    (-103.27451, 0.2, None),
    (1141.72544, 17.28, 1.6968),  # 15
    (-229.34545, 0.2, None),
    (197.29088, 24.94, 1.6968),
    (17773.90764, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.52178, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-21")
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
