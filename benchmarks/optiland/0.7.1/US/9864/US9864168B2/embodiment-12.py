"""Near-infrared lens, 4 elements, 2.5 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.0716, 0.219, -1.5, 3.83, -5.47, 2.28, 0.0),
    3: (0.0, -0.19, -0.484, 0.37, -0.233, 0.0, 0.0, 0.0),
    4: (0.0, -0.315, -0.114, -1.78, 4.07, -1.95, 0.0, 0.0),
    5: (0.0, -0.0693, 0.0766, -1.05, 2.2, -2.1, 0.874, 0.0),
    6: (0.0, 0.27, -0.0799, 0.474, -1.33, 1.86, -0.759, 0.0),
    7: (-0.898, 0.534, -1.27, 2.83, -4.12, 3.55, -1.2, 0.0),
    8: (0.0, -0.244, 0.0975, -0.0258, -0.00357, 0.00444, -0.000867, 0.0),
    9: (-5.22, -0.109, 0.0743, -0.0512, 0.0254, -0.00835, 0.00156, -0.000124),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.091, None),  # 1
    (1.607, 0.55, 1.534),
    (30.068, 0.186, None),
    (-12.787, 0.3, 1.612),
    (-33.168, 0.345, None),  # 5
    (-1.002, 0.453, 1.612),
    (-0.658, 0.08, None),
    (1.844, 0.462, 1.534),
    (0.72, 0.501, None),
    (INF, 0.5, 1.5085),  # 10
    (INF, 0.298, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-12")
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
