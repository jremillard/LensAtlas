"""US12717124B2/example-4: zoom lens, 24 elements, 7.67 to 160.92 mm, f/1.86 to 2.61. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 32

POSITIONS = {  # focal length, F-number, d12, d18, d21, d26, d31
    1: (7.67, 1.86, 0.68, 2.18, 52.9, 0.43, 0.98),
    2: (28.41, 1.86, 32.1, 1.06, 5.96, 10.29, 7.76),
    3: (160.92, 2.61, 50.2, 1.46, 0.39, 2.42, 2.7),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    13: (0.802367, 7.64682e-06, 5.28518e-08, -1.6517e-09, 4.16756e-11, -5.01799e-13, 2.92758e-15, -6.50738e-18),
    27: (-2.01428, -3.46851e-06, 4.54888e-09, -2.81802e-12, -2.27269e-14, 6.88227e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d18, d21, d26, d31):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-136.082, 1.76, (1.9165, 31.6)),  # 1
        (245.057, 5.35, None),
        (-699.405, 6.26, (1.43387, 95.1)),
        (-124.825, 0.19, None),
        (194.401, 9.67, (1.43387, 95.1)),  # 5
        (-133.404, 5.89, None),
        (341.111, 6.81, (1.43387, 95.1)),
        (-190.601, 0.2, None),
        (137.775, 6.9, (1.43387, 95.1)),
        (-850.655, 1.57, None),  # 10
        (53.335, 7.51, (1.755, 52.3)),
        (101.301, d12, None),
        (46.658, 0.8, (2.0509, 26.9)),
        (13.675, 5.3, None),
        (-26.742, 0.6, (1.883, 40.8)),  # 15
        (27.232, 6.63, (1.89286, 20.4)),
        (-11.557, 0.6, (2.001, 29.1)),
        (198.498, d18, None),
        (43.548, 7.3, (1.74077, 27.8)),
        (-13.708, 0.6, (2.001, 29.1)),  # 20
        (-60.04, d21, None),
        (-145.489, 0.75, (1.72916, 54.7)),
        (53.204, 3.25, (1.84666, 23.8)),
        (-236.654, 2.21, None),
        (-33.605, 0.75, (1.883, 40.8)),  # 25
        (-140.63, d26, None),
        (116.494, 5.86, (1.72916, 54.7)),
        (-33.877, 0.15, None),
        (124.143, 6.86, (1.497, 81.5)),
        (-26.764, 1.0, (1.76634, 35.8)),  # 30
        (-105.794, d31, None),
        (INF, 36.04, None),  # 32: stop
        (104.671, 4.85, (1.76182, 26.5)),
        (-81.507, 2.59, None),
        (113.876, 1.0, (1.95375, 32.3)),  # 35
        (21.877, 5.03, (1.54814, 45.8)),
        (90.055, 0.2, None),
        (40.949, 7.16, (1.54814, 45.8)),
        (-26.416, 1.0, (2.001, 29.1)),
        (625.002, 0.18, None),  # 40
        (68.931, 5.95, (1.64, 60.1)),
        (-39.569, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.2, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12717124B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
