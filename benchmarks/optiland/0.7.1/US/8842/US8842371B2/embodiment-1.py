"""Zoom lens, 26 elements, 9.3 to 929.98 mm, f/1.85 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 27
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d17, d26
    1: (3.07, 266.1, 3.0),
    2: (141.07, 100.56, 30.54),
    3: (176.64, 1.96, 93.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-25323.4, -4.13015e-07, -2.14627e-10, 2.26588e-13),
    19: (5225.65, 8.81676e-08, 1.5818e-12, 6.14872e-15),
    25: (-9.48244, -7.57187e-07, -1.54476e-10, 2.42122e-14),
}  # fmt: skip


def rows(d10, d17, d26):
    """Surfaces 1 to 50: radius, thickness, index."""
    return [
        (7000.0, 6.0, 1.834),  # 1
        (345.379, 2.0, None),
        (345.379, 25.91, 1.43387),
        (-527.375, 20.74, None),
        (331.921, 18.73, 1.43387),  # 5
        (-4082.422, 0.25, None),
        (264.903, 19.29, 1.43387),
        (3887.712, 0.25, None),
        (171.964, 16.12, 1.43875),
        (367.798, d10, None),  # 10
        (1547.347, 2.0, 2.0033),
        (43.466, 8.24, None),
        (-55.129, 2.0, 1.883),
        (63.246, 9.63, 1.92286),
        (-66.171, 1.02, None),  # 15
        (-59.413, 2.0, 1.7725),
        (2736.384, d17, None),
        (108.766, 12.13, 1.56907),
        (-3543.181, 0.2, None),
        (100.674, 13.34, 1.497),  # 20
        (-613.181, 0.2, None),
        (103.7, 2.5, 1.84666),
        (60.132, 20.33, 1.43875),
        (-268.844, 0.2, None),
        (201.189, 5.73, 1.43875),  # 25
        (-889.802, d26, None),
        (INF, 5.19, None),
        (186.208, 1.4, 1.816),
        (25.515, 5.51, 1.84666),
        (65.304, 4.72, None),  # 30
        (-74.674, 1.4, 1.883),
        (-336.961, 7.27, None),
        (-23.629, 1.8, 1.7725),
        (72.693, 2.47, 1.84666),
        (304.414, 3.03, None),  # 35
        (INF, 9.6, 1.62041),
        (-33.451, 5.48, None),
        (968.789, 6.61, 1.48749),
        (-42.681, 0.2, None),
        (-147.76, 1.6, 1.883),  # 40
        (38.666, 10.22, 1.497),
        (-52.689, 0.2, None),
        (168.155, 8.81, 1.56732),
        (-28.418, 1.6, 1.883),
        (-157.717, 0.2, None),  # 45
        (106.332, 7.51, 1.48749),
        (-42.361, 14.0, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),
        (INF, 11.99, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8842371B2/embodiment-1")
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
