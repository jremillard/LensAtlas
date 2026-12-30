"""Wide-angle projection lens for a mirror chip, 10.25 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-9.11349, 3.53494e-06, -1.22211e-09, 1.0867e-12, -3.38402e-16),
    4: (-2.075, 1.9695e-06, 1.14573e-09, -4.05748e-13, -7.58541e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (96.2207, 5.0, 1.5891),  # 1
    (44.0825, 8.6751, None),
    (45.7905, 4.0, 1.493),
    (24.2511, 21.3972, None),
    (-18743.8, 2.9, 1.5891),  # 5
    (39.9613, 99.8865, None),
    (95.5649, 4.535, 1.7433),
    (-194.505, 0.2012, None),
    (56.7573, 2.0, 1.7552),
    (71.0455, 34.2892, None),  # 10
    (INF, 6.9464, None),
    (208.69, 3.0021, 1.5891),
    (-21.4703, 1.0286, 1.8061),
    (121.913, 14.048, None),
    (-177.461, 1.8, 1.8061),  # 15
    (38.73, 7.5015, 1.4875),
    (-40.0741, 0.2, None),
    (161.255, 3.7751, 1.4875),
    (-76.2565, 0.2, None),
    (48.1513, 7.5779, 1.4875),  # 20
    (-56.052, 7.1, None),
    (INF, 38.0, 1.6074),
    (INF, 3.0, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-12")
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
