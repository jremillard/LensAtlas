"""US10216072B2/example-1: zoom lens, 18 elements, 22.75 to 39.94 mm, f/2.6 to 2.97. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 2050.0
STOP = 18

POSITIONS = {  # focal length, F-number, d10, d12, d15, d17, d22, d28, d32
    1: (22.75, 2.6, 29.53, 2.51, 3.93, 42.49, 5.78, 6.94, 7.76),
    2: (39.94, 2.97, 6.71, 19.1, 15.47, 5.96, 2.0, 19.27, 30.43),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.59393e-06, -4.4372e-09, 5.58718e-12, -6.07763e-15, 5.10934e-18, -2.58504e-21, 5.88571e-25),
    3: (0.0, -3.84698e-06, 1.10923e-09, -6.65578e-13, -2.22195e-16, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d22, d28, d32):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (269.66, 3.0, (1.516, 64.1)),  # 1
        (53.82, 9.1, None),
        (46.93, 3.0, (1.773, 49.6)),
        (32.6, 15.17, None),
        (-168.33, 2.1, (1.497, 81.5)),  # 5
        (82.31, 10.17, None),
        (-43.6, 2.0, (1.497, 81.5)),
        (409.66, 2.0, None),
        (283.69, 6.6, (1.694, 50.8)),
        (-65.53, d10, None),  # 10
        (90.91, 5.3, (1.678, 55.3)),
        (-147.87, d12, None),
        (65.53, 5.9, (1.717, 29.5)),
        (-100.81, 1.9, (1.805, 25.5)),
        (251.33, d15, None),  # 15
        (-656.56, 1.6, (1.717, 47.9)),
        (50.86, d17, None),
        (INF, 7.2, None),  # 18: stop
        (-34.87, 1.6, (1.606, 43.7)),
        (-193.81, 0.75, None),  # 20
        (111.02, 5.4, (1.808, 22.8)),
        (-65.81, d22, None),
        (-339.98, 1.8, (1.855, 24.8)),
        (56.76, 7.7, (1.516, 64.1)),
        (-56.76, 1.03, None),  # 25
        (-232.28, 8.2, (1.607, 56.8)),
        (-29.11, 2.0, (1.855, 24.8)),
        (-83.7, d28, None),
        (128.06, 9.3, (1.439, 94.7)),
        (-45.05, 2.0, None),  # 30
        (-44.43, 2.4, (1.673, 38.2)),
        (-85.14, d32, None),
        (78.89, 3.8, (1.946, 18)),
        (221.59, 4.5, None),
        (INF, 38.7, (1.516, 64)),  # 35
        (INF, 19.5, (1.841, 25)),
        (INF, 9.87, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US10216072B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 34, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number)) + (
        sum(thickness for _, thickness, _ in table[33:-1])
    )
print(json.dumps(out))
