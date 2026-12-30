"""Camera lens, 9 elements, 36 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 8.51e-07, -4.688e-09, -3.171e-12),
    17: (0.0, 3.741e-06, 4.418e-09, 3.717e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (51.778, 2.4, 1.7725),  # 1
    (25.452, 10.698, None),
    (163.71, 2.4, 1.804),
    (26.571, 0.2, 1.53256),
    (22.112, 12.719, None),  # 5
    (66.269, 7.388, 1.80518),
    (199.085, 4.362, None),
    (47.927, 15.0, 1.51742),
    (-54.997, 8.627, None),
    (38.717, 7.201, 1.48749),  # 10
    (-34.813, 1.501, 1.801),
    (-567.66, 4.462, None),
    (INF, 8.849, None),
    (69.873, 1.5, 1.80518),
    (33.942, 1.231, None),  # 15
    (115.692, 4.462, 1.58636),
    (-47.652, 58.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545824B2/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
