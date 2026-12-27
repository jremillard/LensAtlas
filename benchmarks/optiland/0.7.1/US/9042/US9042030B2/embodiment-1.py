"""US9042030B2/embodiment-1: zoom lens, 12 elements, 28.84 to 67.9 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21, d23
    1: (28.84, 4.12, 0.8, 18.4, 5.49, 6.45, 22.832807),
    2: (47.06, 4.11, 17.06, 7.98, 3.87, 8.07, 30.422792),
    3: (67.9, 4.12, 26.56, 2.02, 2.0, 9.94, 39.243435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-10.0, -7.87474e-07, -1.64263e-09, -1.54101e-11, 5.95661e-14),
    5: (0.0, -9.12898e-06, -3.02098e-08, -1.066e-10, -1.22398e-12),
    11: (0.0, -3.59523e-06, -2.02675e-08, 3.33129e-10, -1.3205e-12),
    14: (0.0, 4.19351e-06, -4.65184e-08, 9.8122e-10, -4.61583e-12),
    18: (0.0, -1.61327e-05, 2.98297e-08, -4.27852e-10, -2.47093e-13),
    19: (0.0, 2.40463e-06, 5.51724e-08, -9.98563e-10, 1.9381e-12),
    20: (0.0, -6.221e-06, 1.80231e-07, -3.82331e-09, 1.80306e-11),
    21: (0.0, -4.39363e-06, 9.30265e-08, -2.99061e-09, 1.49891e-11),
}  # fmt: skip


def rows(d3, d9, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (49.81, 1.9, (1.8467, 23.78)),  # 1
        (39.45, 9.57, (1.618, 63.39)),
        (249.93, d3, None),
        (83.65, 1.2, (1.882, 37.22)),
        (15.43, 8.07, None),  # 5
        (-96.09, 0.8, (1.8042, 46.5)),
        (81.38, 0.5, None),
        (34.38, 3.8, (1.9229, 20.88)),
        (2001.28, d9, None),
        (INF, 1.5, None),  # 10: stop
        (22.44, 1.93, (1.882, 37.22)),
        (39.42, 2.54, None),
        (112.89, 1.85, (1.6188, 63.85)),
        (-84.01, 5.27, None),
        (-34.03, 0.9, (1.7552, 27.53)),  # 15
        (16.8, 5.29, (1.497, 81.61)),
        (-34.01, 3.34, None),
        (38.67, 6.0, (1.7308, 40.5)),
        (-28.5, d19, None),
        (86.47, 0.8, (1.6935, 53.2)),  # 20
        (23.23, d21, None),
        (-75.65, 2.0, (1.5168, 64.2)),
        (-1017.71, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9042030B2/embodiment-1")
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
