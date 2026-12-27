"""US12717124B2/example-1: zoom lens, 24 elements, 7.59 to 189.85 mm, f/1.86 to 2.99. Optiland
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

POSITIONS = {  # focal length, F-number, d12, d21, d26, d31
    1: (7.59, 1.86, 0.74, 53.78, 0.68, 4.96),
    2: (29.01, 1.86, 35.44, 6.47, 9.56, 8.69),
    3: (189.85, 2.99, 55.42, 0.76, 0.76, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    13: (19.206, 1.59814e-05, -6.03697e-08, 1.798e-09, -2.2275e-11, 9.78754e-14, 1.54676e-16, -1.41285e-18),
    27: (2.00165, -3.84301e-06, 6.96264e-09, -2.29378e-11, 5.43314e-14, -3.95827e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d21, d26, d31):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-175.193, 1.76, (1.8919, 37.1)),  # 1
        (140.918, 2.73, None),
        (192.043, 9.94, (1.43387, 95.1)),
        (-153.079, 0.2, None),
        (235.262, 7.77, (1.43387, 95.1)),  # 5
        (-192.675, 6.79, None),
        (132.94, 7.31, (1.43387, 95.1)),
        (-860.016, 0.2, None),
        (127.512, 9.88, (1.43387, 95.1)),
        (-242.544, 0.17, None),  # 10
        (57.253, 5.88, (1.76385, 48.5)),
        (88.704, d12, None),
        (104.775, 0.8, (2.0509, 26.9)),
        (13.483, 4.98, None),
        (-30.419, 0.6, (1.883, 40.8)),  # 15
        (96.765, 6.65, (1.89286, 20.4)),
        (-9.89, 0.6, (2.001, 29.1)),
        (-607.899, 0.38, None),
        (47.716, 6.09, (1.74077, 27.8)),
        (-15.521, 0.6, (2.001, 29.1)),  # 20
        (-54.137, d21, None),
        (-144.355, 0.75, (1.72916, 54.7)),
        (49.238, 3.28, (1.84666, 23.8)),
        (-283.2, 2.33, None),
        (-32.38, 0.75, (1.883, 40.8)),  # 25
        (-131.304, d26, None),
        (137.801, 5.91, (1.72916, 54.7)),
        (-32.006, 0.15, None),
        (170.67, 6.84, (1.497, 81.5)),
        (-25.422, 1.0, (1.76634, 35.8)),  # 30
        (-83.317, d31, None),
        (INF, 35.42, None),  # 32: stop
        (69.395, 5.76, (1.76182, 26.5)),
        (-80.413, 1.46, None),
        (337.521, 1.0, (1.95375, 32.3)),  # 35
        (23.319, 5.42, (1.54814, 45.8)),
        (352.852, 0.2, None),
        (50.942, 7.15, (1.54814, 45.8)),
        (-23.45, 1.0, (2.001, 29.1)),
        (617.972, 0.47, None),  # 40
        (90.627, 6.09, (1.64, 60.1)),
        (-33.983, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.11, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12717124B2/example-1")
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
