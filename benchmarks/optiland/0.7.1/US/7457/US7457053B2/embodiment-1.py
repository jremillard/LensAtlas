"""Camera lens, 4 elements, 2.073 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.387253, -0.20637, 0.42681, -1.4012),
    5: (-60.6302, 0.092441, -0.15807, 1.712092),
    6: (-11.5394, -0.10171, -1.27403, 0.841102),
    9: (-7.06865, -0.10144, -0.25405, 0.085971),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1736, None),  # 1
    (0.8962, 0.25, 1.4431),
    (INF, 0.65, 1.474),
    (INF, 0.13, 1.4821),
    (1.5091, 0.2382, None),  # 5
    (0.7668, 0.13, 1.4431),
    (INF, 0.4, 1.474),
    (INF, 0.12, 1.4431),
    (0.9645, 0.6426, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7457053B2/embodiment-1")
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
