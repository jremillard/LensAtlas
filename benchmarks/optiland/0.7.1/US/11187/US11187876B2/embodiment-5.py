"""Zoom lens, 25 elements, 30 to 300 mm, f/2.8 to 3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4861  # um
STOP = 29
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d20, d23, d28
    1: (2.26, 56.52, 1.07, 12.85),
    2: (40.82, 4.0, 21.03, 6.86),
    3: (61.58, 1.54, 0.99, 8.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-406.998, -4.85801e-08, 4.75097e-11, -1.57424e-14, 3.43992e-18, -3.26517e-22),
    20: (363.463, -7.73327e-06, -6.55751e-09, -6.32564e-12, -4.60157e-14, -5.86658e-17),
    24: (-1.83818, -1.47814e-06, 3.85158e-10, 1.29703e-12, -4.68345e-15, 4.67622e-18),
}  # fmt: skip


def rows(d13, d20, d23, d28):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (-743.929, 2.8, 1.74951),  # 1
        (127.028, 0.96, None),
        (122.888, 5.79, 1.95906),
        (213.798, 1.82, None),
        (174.979, 9.85, 1.60311),  # 5
        (-717.708, 8.88, None),
        (166.372, 2.5, 1.84666),
        (77.647, 15.25, 1.43875),
        (-1669.386, 11.5, None),
        (116.892, 7.27, 1.43387),  # 10
        (360.65, 0.2, None),
        (99.645, 11.54, 1.618),
        (-884.714, d13, None),
        (-112.589, 0.95, 1.72916),
        (19.479, 6.12, None),  # 15
        (-71.554, 0.75, 1.497),
        (124.877, 5.65, 1.85478),
        (-26.527, 0.63, None),
        (-25.329, 1.2, 1.90525),
        (-314.134, d20, None),  # 20
        (-81.871, 3.89, 1.8081),
        (-38.615, 1.1, 1.90525),
        (-177.519, d23, None),
        (58.283, 8.34, 1.72916),
        (-79.807, 0.2, None),  # 25
        (78.8, 1.1, 1.85478),
        (39.714, 4.88, 1.43875),
        (140.505, d28, None),
        (INF, 1.93, None),
        (909.917, 6.01, 1.48749),  # 30
        (-38.868, 1.2, 2.001),
        (-228.392, 0.15, None),
        (180.146, 4.74, 1.72825),
        (-79.009, 24.36, None),
        (173.958, 5.26, 1.43875),  # 35
        (-53.593, 0.99, None),
        (37.156, 8.07, 1.8081),
        (-53.142, 0.9, 1.95375),
        (30.023, 3.64, None),
        (52.973, 7.43, 1.48749),  # 40
        (-27.317, 1.0, 2.001),
        (64.738, 4.49, None),
        (68.229, 6.33, 1.62004),
        (-49.277, 40.97, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11187876B2/embodiment-5")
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
