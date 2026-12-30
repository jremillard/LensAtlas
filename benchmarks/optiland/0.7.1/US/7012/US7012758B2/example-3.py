"""Wide-angle projection lens for a mirror chip, 10.27 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.86672, -7.28644e-06, -4.40925e-09, -1.05076e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (63.1684, 3.2, 1.6584),  # 1
    (35.0827, 11.1511, None),
    (62.5986, 2.5, 1.6969),
    (28.1171, 7.141, None),
    (35.4529, 3.0, 1.5305),  # 5
    (16.4013, 20.0, None),
    (INF, 68.0, 1.5168),
    (INF, 5.0, None),
    (144.486, 3.7698, 1.7859),
    (-127.033, 10.915, None),  # 10
    (44.023, 2.273, 1.834),
    (85.0514, 21.6281, None),
    (INF, 5.2112, None),
    (-54.9227, 1.0, 1.8061),
    (22.8877, 3.7423, 1.4875),  # 15
    (-37.9554, 13.3324, None),
    (124.384, 1.2, 1.8061),
    (40.0839, 7.2286, 1.4875),
    (-35.8643, 0.2, None),
    (33.4548, 6.9521, 1.497),  # 20
    (-83.4014, 4.833, None),
    (INF, 24.0, 1.5168),
    (INF, 3.5, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-3")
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
