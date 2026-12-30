"""Camera lens, 3 elements, 3.382 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-50.0, 0.019628, 0.0042261, -0.0014046, 0.00024571),
    2: (-7.1499, 0.0463, 0.0058156, -0.0055287, 0.0025143),
    4: (-2.0, -0.036178, -0.035359, 0.033661, -0.076906),
    5: (-2.0, 0.0088131, -0.10394, 0.066365, -0.021004),
    6: (-2.9193, -0.051842, 0.00075512, 0.0023514, -0.0021619),
    7: (-5.5157, -0.044404, 0.019663, -0.0073281, 0.00092529),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-10.748, 0.756, 1.53048),  # 1
    (-6.165, 0.933, None),
    (INF, 0.5, None),
    (-12.672, 1.734, 1.48749),
    (-0.898, 0.1, None),  # 5
    (5.623, 0.7, 1.5834),
    (1.145, 1.3, None),
    (INF, 0.5, 1.5168),
    (INF, 0.5357336, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7031079B2/example-1")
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
