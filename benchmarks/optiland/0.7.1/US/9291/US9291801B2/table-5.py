"""Wide-angle lens, 5 elements, 2.81 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.006122, 0.0001325),
    2: (0.0, 0.01089, 0.001092),
    3: (0.0, 0.03432, -0.003574),
    4: (0.0, 0.01645, -0.008742),
    5: (0.0, -0.006754, 0.0005487),
    6: (0.0, 0.006659, -0.000122),
    8: (0.0, 0.01369, -0.003183),
    9: (0.0, 0.03005, -0.00368),
    10: (0.0, 0.06832, 0.002619),
    11: (0.0, 0.04299, 0.008764),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.246, 0.6, 1.531),  # 1
    (19.624, 0.694, None),
    (92.599, 0.6, 1.531),
    (1.957, 2.227, None),
    (-7.33, 1.212, 1.531),  # 5
    (-2.483, 1.117, None),
    (INF, 0.328, None),
    (2.502, 1.561, 1.531),
    (-1.902, 0.1, None),
    (-1.585, 0.37, 1.634),  # 10
    (-5.886, 0.7, None),
    (INF, 0.7, 1.517),
    (INF, 1.529, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291801B2/table-5")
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
