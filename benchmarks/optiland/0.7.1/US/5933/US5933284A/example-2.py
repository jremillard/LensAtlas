"""Zoom lens, 6 elements, 24.7 to 46.8 mm, f/4.1 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (6.7, 5.361863),
    2: (3.48, 14.217104),
    3: (1.1, 26.640031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.000447458, 2.26896e-06, -1.18393e-06, 6.56776e-08),
    8: (0.0, -0.000159469, -3.79358e-06, 5.38135e-08, 7.64186e-09),
    9: (0.0, 0.000161046, 6.09407e-06, -2.69311e-07, 3.57797e-09),
    10: (0.0, -2.73258e-05, 2.33999e-06, -1.30918e-07, 1.3678e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (13.903, 1.5, 1.66672),  # 1
        (19.226, 1.8, None),
        (-13.712, 0.7, 1.84666),
        (-32.681, 2.6, None),
        (20.14, 2.0, 1.62299),  # 5
        (-19.132, 0.5, None),
        (-11.441, 1.4, 1.58913),
        (-9.098, d8, None),
        (-24.0, 2.0, 1.492),
        (-24.659, 4.96, None),  # 10
        (-7.089, 1.1, 1.72916),
        (-17.364, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933284A/example-2")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
