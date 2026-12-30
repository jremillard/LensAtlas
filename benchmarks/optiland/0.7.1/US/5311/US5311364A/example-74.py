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
    7: (-0.058301, 1.29324e-05, -4.07523e-08, 6.08806e-10, -7.34871e-12),
    10: (0.003711, -3.4588e-07, -1.72019e-09, 1.20527e-10, 1.02839e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.151, 5.762, 1.72916),  # 1
    (119.161, 1.763, 1.78472),
    (44.562, 0.1, None),
    (13.176, 3.196, 1.84666),
    (9.449, 10.489, None),  # 5
    (-10.848, 3.561, 1.74077),
    (-16.559, 0.1, None),
    (-146.457, 1.0, 1.68893),
    (81.221, 5.971, 1.72916),
    (-19.532, 28.367, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.095121, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-74")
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
