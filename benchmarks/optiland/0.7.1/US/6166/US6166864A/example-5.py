"""Zoom lens, 10 elements, 1 to 20 mm, f/1.89 to 3.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d21
    1: (0.17, 7.07, 2.51, 1.22, 1.317221),
    2: (5.43, 1.81, 1.24, 2.5, 1.316835),
    3: (6.91, 0.33, 2.95, 0.78, 1.336703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.170649, 6.917e-05, 0.000375749, -0.00112207, 0.00039987, 0.00035913),
    15: (-2.43481, -0.0130559, -0.00105458, -0.00416775, -0.0012287, 0.0),
    16: (0.253727, -0.00897451, -0.00143273, -0.00376794, -0.000923858, 2.32567e-06),
}  # fmt: skip


def rows(d5, d13, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (13.233, 0.34, 1.84666),  # 1
        (7.17, 1.27, 1.603112),
        (-105.995, 0.05, None),
        (6.33, 0.68, 1.696797),
        (14.095, d5, None),  # 5
        (7.072, 0.2, 1.834807),
        (1.465, 0.8, None),
        (-30.695, 0.17, 1.834),
        (6.535, 0.07, None),
        (2.273, 0.68, 1.84666),  # 10
        (-20.04, 0.06, None),
        (-6.212, 0.17, 1.882997),
        (4.029, d13, None),
        (INF, 0.24, None),
        (7.266, 0.42, 1.58913),  # 15
        (-6.822, d16, None),
        (3.832, 0.2, 1.805181),
        (1.708, 0.73, 1.622992),
        (-5.692, d19, None),
        (INF, 0.8, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6166864A/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
