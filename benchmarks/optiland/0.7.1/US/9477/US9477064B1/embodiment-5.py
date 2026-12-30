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
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.97317, -0.00031359, -1.1772e-16, 1.0499e-22, -2.0882e-27),
    18: (1.9906, 0.00012641, 6.4602e-18, -5.5228e-24, -8.8553e-29),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.484, 1.5, 1.491),  # 1
    (21.829, 1.324, None),
    (14.54, 0.8, 1.729),
    (3.484, 3.412, None),
    (-7.956, 0.75, 1.517),  # 5
    (4.221, 0.496, None),
    (6.734, 2.42, 1.834),
    (-6.734, 0.135, None),
    (-5.596, 3.881, 1.517),
    (-4.996, 0.1, None),  # 10
    (INF, 0.1, None),
    (5.05, 2.133, 1.603),
    (-3.424, 0.5, 1.699),
    (4.924, 0.358, None),
    (18.288, 1.236, 1.729),  # 15
    (-38.49, 1.321, None),
    (8.467, 3.717, 1.514),
    (-9.596, 1.0, None),
    (INF, 0.3, 1.517),
    (INF, 1.218, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9477064B1/embodiment-5")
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
