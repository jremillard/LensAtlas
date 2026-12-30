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
    3: (1.441772, 3.21264e-06, -1.00346e-08, -5.65401e-11, 6.80639e-13),
    7: (0.001046, 7.54201e-06, -7.76313e-08, 1.44243e-09, -3.16283e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.076, 5.777, 1.72916),  # 1
    (96.989, 2.467, 1.78472),
    (46.063, 0.1, None),
    (17.021, 3.738, 1.84666),
    (11.08, 10.051, None),  # 5
    (-9.214, 3.024, 1.74077),
    (-12.87, 0.1, None),
    (-224.899, 1.0, 1.68893),
    (62.509, 5.798, 1.72916),
    (-21.775, 26.028, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.096578, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-65")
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
