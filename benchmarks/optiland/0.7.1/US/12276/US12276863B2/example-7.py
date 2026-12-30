"""Wide-angle lens, 3 elements, 0.565 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.028  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.82995, 1.95941, -9.41015, 12.2664, -10.3796, 25.058, -19.9537),
    4: (-2.78973, 7.70474, -70.535, 641.973, -4323.91, 14915.6, -19647.0),
    7: (-44.3879, 3.13426, -41.0059, 338.398, -1580.08, 3733.65, -3539.36),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.24, 1.5168),  # 1
    (INF, 0.176, 1.5229),
    (0.2457, 0.341, None),
    (0.2957, 0.418, 1.5229),
    (INF, 0.3, 1.5168),  # 5
    (INF, 0.122, None),
    (0.7245, 0.135, 1.5229),
    (INF, 0.3, 1.5168),
    (INF, 0.553, 1.5168),
    (INF, 0.02, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12276863B2/example-7")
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
