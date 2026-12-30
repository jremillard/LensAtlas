"""Miniature camera lens, 3 elements, 1.24 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.9566, -0.54445, 1.2215, -7.7254, -622.92, -15113.0, 143330.0),
    4: (11.982, -2.8218, -2.2349, 21.695, 258.77, 1790.8, -4866.1),
    5: (-0.25128, -4.259, 56.898, 65.023, 361.31, -11856.0, 40487.0),
    6: (0.89298, -4.1282, 44.471, 2.9344, -253.3, -424.75, 3475.6),
    7: (-5.8224, -2.0766, 6.0519, -7.2777, -14.366, 33.116, -13.66),
    8: (-3.6944, -1.8624, 5.3892, -9.6768, 5.5155, 4.9208, -6.4993),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, -0.025, None),
    (0.886, 0.331, 1.544),
    (-1.466, 0.121, None),
    (-0.421, 0.192, 1.651),  # 5
    (-0.694, 0.163, None),
    (0.477, 0.251, 1.535),
    (0.547, 0.34, None),
    (INF, 0.21, 1.517),
    (INF, 0.15, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9733452B2/example-2")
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
