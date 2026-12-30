"""Camera lens, 4 elements, 2.019 mm. Optiland 0.7.1.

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
    2: (0.163162, -0.15643, 0.519699, -1.63154),
    5: (-70.1805, 0.223508, -0.11752, 2.258403),
    6: (-35.9372, -0.01905, -1.59915, 0.904728),
    9: (-4.27854, -0.18522, -0.23443, 0.056815),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (0.8493, 0.25, 1.4431),
    (INF, 0.6, 1.474),
    (INF, 0.0789, 1.4821),
    (2.281, 0.3036, None),  # 5
    (1.3276, 0.0894, 1.4431),
    (INF, 0.4, 1.474),
    (INF, 0.1458, 1.4431),
    (1.9554, 0.633, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7457053B2/embodiment-2")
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
