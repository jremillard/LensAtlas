"""Camera lens, 4 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    4: (-0.322417, -0.00473875, -3.16169e-07, 8.17882e-10, 1.98606e-11, 8.95203e-15),
    8: (-2.2777, -0.00377194, -2.1689e-05, -3.86175e-08, 1.20709e-10, -3.09245e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.95, 12.42, 1.6968),  # 1
    (65.617, 3.38, None),
    (-87.414, 2.35, 1.567),
    (25.127, 5.7, None),
    (32.538, 5.64, 1.492),  # 5
    (-55.053, 26.96, None),
    (-16.916, 3.3, 1.567),
    (-24.191, 49.27053, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4688903A/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
