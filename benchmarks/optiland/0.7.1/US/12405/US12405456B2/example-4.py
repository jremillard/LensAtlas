"""US12405456B2/example-4: zoom lens, 24 elements, 24.78 to 102.06 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d24, d34, d36, d38, d43
    1: (24.78, 2.9, 0.8, 42.76, 19.63, 2.5, 8.07, 6.12, 11.63),
    2: (50.31, 2.9, 16.58, 21.9, 10.61, 1.78, 7.9, 7.0, 25.76),
    3: (102.06, 2.9, 34.7, 2.98, 0.79, 1.1, 7.19, 25.75, 19.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 3.72124e-06, 3.39835e-10, 6.96887e-13, 0.0),
    32: (0.0, -7.10364e-06, -3.27713e-09, -1.38031e-12, 0.0),
    37: (0.0, 1.68172e-06, 3.21879e-09, 5.86323e-12, -1.2647e-14),
}  # fmt: skip


def rows(d8, d15, d24, d34, d36, d38, d43):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (-266.746, 1.6, (1.90043, 37.4)),  # 1
        (98.34, 2.81, None),
        (192.058, 6.58, (1.53775, 74.7)),
        (-241.263, 0.15, None),
        (119.575, 5.31, (1.72916, 54.7)),  # 5
        (-1682.093, 0.15, None),
        (76.157, 6.72, (1.72916, 54.7)),
        (-880.3, d8, None),
        (915.083, 1.2, (1.883, 40.8)),
        (29.841, 5.73, None),  # 10
        (-218.33, 1.0, (1.59522, 67.7)),
        (63.389, 3.69, None),
        (-74.215, 1.1, (1.497, 81.5)),
        (41.057, 4.98, (1.77047, 29.7)),
        (-204.631, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (78.578, 3.15, (1.84666, 23.8)),
        (-594.031, 0.6, None),
        (59.615, 1.2, (2.001, 29.1)),
        (36.734, 7.47, (1.51742, 52.4)),  # 20
        (-83.322, 3.11, None),
        (-44.261, 0.05, (1.59022, 30.1)),
        (-47.091, 1.2, (1.7725, 49.6)),
        (-640.625, d24, None),
        (255.634, 8.1, (1.497, 81.5)),  # 25
        (-27.474, 1.3, (1.90043, 37.4)),
        (-222.061, 0.15, None),
        (41.537, 8.18, (1.497, 81.5)),
        (-105.932, 2.3, None),
        (63.231, 6.49, (1.497, 81.5)),  # 30
        (-97.379, 0.15, None),
        (85.354, 2.4, (1.854, 40.4)),
        (34.925, 8.89, (1.60311, 60.6)),
        (-78.017, d34, None),
        (157.315, 1.2, (1.72916, 54.7)),  # 35
        (28.256, d36, None),
        (47.159, 4.54, (1.58313, 59.4)),
        (160.935, d38, None),
        (210.344, 5.69, (1.80518, 25.4)),
        (-46.896, 1.5, (1.48749, 70.2)),  # 40
        (59.11, 9.57, None),
        (-33.883, 1.2, (2.00069, 25.5)),
        (-66.006, d43, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12405456B2/example-4")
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
