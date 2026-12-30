"""Zoom lens, 6 elements, 22.76 to 58.47 mm, f/3.9 to 10.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.1, 3.594626),
    2: (6.04, 14.430431),
    3: (3.1, 34.571113),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.43102, -0.0001468, 2.4434e-06, -7.7106e-08, -2.1967e-10, 0.0),
    4: (-0.080506, 7.5166e-05, 4.9071e-06, -7.313e-08, 0.0, 0.0),
    7: (-0.020847, 7.6625e-05, 3.8347e-06, -6.081e-08, -1.5587e-08, 6.9708e-10),
    8: (48.535, 0.0001755, 3.327e-06, -2.1022e-07, 3.5096e-09, -2.0421e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 1.0, 1.834),  # 1
        (35.08, 0.9, None),
        (36.014, 1.5, 1.583),
        (35.462, 5.88, None),
        (15.665, 0.8, 1.834),  # 5
        (11.502, 3.33, 1.48749),
        (-10.284, d7, None),
        (-81.497, 1.7, 1.497),
        (-92.585, 5.55, None),
        (-8.381, 1.2, 1.7725),  # 10
        (-30.243, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185050B1/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
