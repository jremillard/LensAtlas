"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.007367, 2.1035e-06, 6.70922e-09, -1.73856e-09, 3.48093e-11),
    10: (-0.037805, 1.64953e-06, -4.20483e-09, 2.42853e-11, -6.97238e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.776, 5.92, 1.72916),  # 1
    (105.635, 2.206, 1.78472),
    (41.421, 0.1, None),
    (14.265, 3.171, 1.84666),
    (10.219, 10.222, None),  # 5
    (-9.228, 2.788, 1.74077),
    (-12.643, 0.1, None),
    (-128.4, 1.0, 1.68893),
    (69.461, 5.488, 1.72916),
    (-20.696, 27.811, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.134001, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-80")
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
