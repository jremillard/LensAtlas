"""Camera lens, 4 elements, 6.39 mm, f/4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-5.9579, -0.0072378, 0.018082, -0.0035411, -0.00094281, -0.00060949, 0.00035637, -5.0158e-06, -1.3664e-05),
    7: (-2.6651, -0.012304, 0.017313, -0.003442, -0.0018666, -0.0007682, 0.00099373, -0.00028723, 2.7178e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.6108, 1.7, 1.84666),  # 1
    (-13.6108, 1.3, None),
    (-3.0178, 0.6, 1.92286),
    (24.2458, 3.7, 1.816),
    (-3.6787, 0.25, None),  # 5
    (3.85, 1.5, 1.4902),
    (4.25, 4.225, None),
    (INF, 1.3, 1.5168),
    (INF, 0.000136, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747810B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
