"""Zoom lens, 6 elements, 38.9 to 90.501 mm, f/4.27 to 9.93. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (11.9263, 7.20394),
    2: (5.397, 23.778242),
    3: (0.9392, 50.104761),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (9.8812, -0.00017604, -2.6124e-06, 4.367e-08, -2.127e-10),
    2: (0.0, -0.0002679, 1.8401e-06, -1.6242e-08, 2.4349e-10),
    3: (0.0, -0.00024599, 4.0107e-06, -8.6776e-08, 6.3694e-10),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    9: (0.0, -0.00010211, 2.2447e-06, -2.5139e-07, 5.9558e-09),
    10: (-21.809, -0.00018721, 6.2311e-06, -5.6663e-08, 1.7905e-10),
    11: (0.0, 8.3867e-05, 1.4404e-06, 7.857e-09, -1.2569e-10),
    12: (0.0, 7.7674e-05, 9.0257e-07, -6.2499e-09, 1.0137e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-32.1924, 1.8, 1.57099),  # 1
        (-144.9096, 0.1, None),
        (11.4315, 3.8478, 1.497),
        (-17.6156, 0.063, None),
        (47.8312, 3.0, 1.741),  # 5
        (8.7325, 1.5, None),
        (INF, 1.4, None),
        (29.339, 4.0, 1.497),
        (-22.3909, d9, None),
        (-21.6688, 2.55, 1.84666),  # 10
        (-14.9767, 3.727, None),
        (-10.6815, 1.0, 1.804),
        (-62.2204, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6717741B2/example-2")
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
