"""Camera lens, 9 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.1655, 0.00028523, 3.1698e-06, -5.1944e-22, -4.3444e-27),
    18: (2.4119, 0.0032268, 2.677e-17, 5.3881e-24, -3.9492e-29),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.838, 1.413, 1.517),  # 1
    (7.266, 3.335, None),
    (13.49, 0.754, 1.729),
    (3.574, 3.683, None),
    (-8.539, 0.706, 1.517),  # 5
    (4.975, 0.376, None),
    (7.076, 2.451, 1.834),
    (-7.076, 0.143, None),
    (-5.969, 4.709, 1.517),
    (-5.404, 0.387, None),  # 10
    (INF, 0.094, None),
    (4.554, 2.039, 1.603),
    (-3.375, 0.471, 1.699),
    (4.66, 0.278, None),
    (11.998, 1.129, 1.729),  # 15
    (670.707, 1.923, None),
    (7.053, 2.864, 1.514),
    (-8.936, 1.0, None),
    (INF, 0.3, 1.517),
    (INF, 1.057, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9477064B1/embodiment-2")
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
