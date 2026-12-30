"""Camera lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.001725, -8.384e-05, 2.381e-06, -2.2737e-06),
    7: (0.0, 0.004922, -0.0005075, 1.629e-05, -1.2376e-06),
    10: (-286.3, 0.01221, -0.0008762, -3.653e-05, 0.0),
    11: (1.0, 0.01012, -0.0003006, -4.311e-05, 2.3623e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.741, 1.2, 1.51633),  # 1
    (6.969, 9.98, None),
    (-3.873, 2.18, 1.804),
    (-4.946, 0.1, None),
    (INF, 0.25, None),  # 5
    (5.079, 2.62, 1.59522),
    (-5.819, 0.1, None),
    (6.886, 1.2, 1.95906),
    (3.399, 0.81, None),
    (-22.676, 2.21, 1.48749),  # 10
    (-23.312, 2.82, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
