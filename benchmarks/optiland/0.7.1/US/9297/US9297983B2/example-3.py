"""Camera lens, 7 elements, 24.9 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    3: (-0.7723, -3.6748e-05, -3.4508e-07, -5.0037e-11, -3.4626e-11, 0.0, 0.0, 0.0, 0.0),
    11: (0.88307, 9.9594e-05, -1.683e-07, 2.4692e-08, -4.8304e-10, 5.0103e-12, -7.8821e-15, -3.1039e-16, 2.24e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-39.623, 0.8, 1.6727),  # 1
    (15.353, 0.1, None),
    (13.473, 2.22, 1.85135),
    (-101.479, 0.1, None),
    (INF, 4.2, None),  # 5
    (56.606, 3.05, 1.883),
    (-9.77, 0.8, 1.6398),
    (880.538, 4.98, None),
    (-15.02, 0.8, 1.64769),
    (18.672, 4.94, 1.8514),  # 10
    (-15.542, 0.8, None),
    (-14.554, 1.0, 1.6889),
    (-55.7805, 11.12, None),
    (INF, 1.3, 1.5168),
    (INF, 0.520817, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9297983B2/example-3")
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
