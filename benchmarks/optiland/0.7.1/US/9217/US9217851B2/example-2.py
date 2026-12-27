"""US9217851B2/example-2: zoom lens, 17 elements, 16.49 to 33.94 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d8, d13, d16, d23, d31
    1: (16.49, 2.91, 29.62, 10.71, 1.0, 10.1, 39.454219),
    2: (23.7, 2.91, 12.8, 9.98, 6.19, 4.91, 48.765287),
    3: (33.94, 2.91, 1.99, 5.36, 10.11, 0.98, 65.236082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (25.5273, 9.46075e-07, 1.74787e-09, -3.10852e-13, -1.9799e-16),
    2: (-1.32889, -3.50901e-06, -5.21122e-09, -2.85662e-11, 3.08407e-14),
    3: (-24871.4, -7.71603e-06, 6.08601e-09, 1.27414e-11, -1.40967e-14),
    4: (10.6865, 2.69825e-06, 2.90854e-08, 5.40256e-11, -8.7056e-14),
    29: (5.47709, 8.99092e-06, 3.22048e-09, 4.88293e-12, 2.48336e-14),
}  # fmt: skip


def rows(d8, d13, d16, d23, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (183.061, 3.6, (1.7725, 49.6)),  # 1
        (18.775, 10.57, None),
        (1058.296, 2.6, (1.854, 40.4)),
        (68.022, 8.64, None),
        (-47.914, 1.7, (1.816, 46.6)),  # 5
        (1591.821, 0.15, None),
        (71.381, 6.86, (1.76182, 26.5)),
        (-86.077, d8, None),
        (247.846, 2.76, (1.91082, 35.3)),
        (-132.691, 0.15, None),  # 10
        (78.424, 1.3, (1.80809, 22.8)),
        (22.742, 8.16, (1.69895, 30.1)),
        (2407.764, d13, None),
        (43.534, 1.4, (1.84666, 23.9)),
        (27.861, 9.26, (1.48749, 70.2)),  # 15
        (-54.039, d16, None),
        (INF, 2.36, None),  # 17: stop
        (-227.039, 1.25, (1.91082, 35.3)),
        (81.866, 3.14, None),
        (-36.296, 1.0, (1.7725, 49.6)),  # 20
        (34.161, 4.9, (1.80809, 22.8)),
        (-154.966, 1.0, None),
        (INF, d23, None),
        (30.92, 7.56, (1.43875, 94.9)),
        (-73.302, 0.15, None),  # 25
        (42.823, 1.4, (1.883, 40.8)),
        (21.224, 15.56, (1.497, 81.5)),
        (-23.116, 1.6, (1.854, 40.4)),
        (-65.384, 0.94, None),
        (-54.664, 3.55, (1.48749, 70.2)),  # 30
        (-30.624, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9217851B2/example-2")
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
