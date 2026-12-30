"""Camera lens, 6 elements, 23.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (2.11038, 0.00015247, 1.9472e-06, -4.1778e-08, 3.3666e-10, 0.0),
    11: (-0.2896, 5.8047e-05, 3.621e-07, -3.9256e-09, 9.6925e-11, -3.7963e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16.243, 1.0, 1.6889),  # 1
    (28.177, 0.89, None),
    (20.469, 2.96, 1.83481),
    (-16.646, 0.1, None),
    (INF, 4.41, None),  # 5
    (-19.793, 1.46, 1.883),
    (-13.437, 3.41, None),
    (-9.843, 1.0, 1.9229),
    (-22.245, 0.1, None),
    (-109.555, 3.38, 1.8514),  # 10
    (-10.743, 2.56, None),
    (-16.519, 1.0, 1.5955),
    (67.7848, 12.52, None),
    (INF, 1.3, 1.5168),
    (INF, 0.493313, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9297983B2/example-8")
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
