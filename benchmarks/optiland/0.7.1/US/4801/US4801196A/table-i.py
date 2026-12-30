"""Wide angle projection television lens, 58.5 mm F/1.13, table I. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.457e-07, -2.538e-12, 4.302e-15, 6.243e-18, 1.216e-21, -5.961e-25),
    2: (0.01, 5.279e-07, 1.122e-11, 1.713e-13, -3.523e-17, -7.186e-22, 1.922e-23),
    3: (-1.0, 2.673e-07, 5.103e-11, 1.719e-13, -7.333e-17, -1.611e-20, -1.231e-23),
    4: (0.0, 8.443e-07, 3.302e-10, 1.383e-14, -9.837e-17, -6.026e-22, 2.859e-24),
    5: (0.01, -4.808e-07, -1.189e-10, 2.669e-14, 3.719e-17, 5.881e-21, -3.622e-24),
    6: (0.0, 3.266e-07, 2.25e-11, -2.428e-14, -5.035e-18, -7.435e-22, -1.628e-24),
    7: (-1.0, -9.782e-06, 4.308e-10, -5.173e-12, 7.128e-15, -2.507e-18, -8.975e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (216.55, 6.243, 1.491),  # 1
    (75.17, 71.758, None),
    (45.74, 25.035, 1.491),
    (-421.862, 0.239, None),
    (293.042, 21.064, 1.491),  # 5
    (-75.674, 40.198, None),
    (-43.319, 2.0, 1.491),
    (INF, 9.359394, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4801196A/table-i")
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
