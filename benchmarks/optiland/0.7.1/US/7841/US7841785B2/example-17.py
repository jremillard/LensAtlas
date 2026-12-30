"""Camera lens, 6 elements, 2.897 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.288, -0.0453, 0.0212, -0.143),
    5: (2.82, 0.122, 0.114, 0.305),
    6: (4.87, -0.0536, 0.26, 1.53),
    9: (-0.00563, 0.224, 0.177, 0.546),
    10: (-1.4, 0.214, 0.00181, -0.0127),
    13: (-5.44, -0.0115, -0.0107, 0.00478),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.907, 0.202, 1.5071),  # 1
    (INF, 0.135, 1.4874),
    (INF, 0.32, 1.4874),
    (INF, 0.08, 1.5071),
    (2.328, 0.25, None),  # 5
    (-1.384, 0.053, 1.5071),
    (INF, 0.3, 1.4874),
    (INF, 0.25, 1.5071),
    (-0.905, 0.594, None),
    (-0.902, 0.08, 1.5071),  # 10
    (INF, 0.3, 1.4874),
    (INF, 0.25, 1.5071),
    (-5.158, 0.355, None),
    (INF, 0.013296, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7841785B2/example-17")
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
