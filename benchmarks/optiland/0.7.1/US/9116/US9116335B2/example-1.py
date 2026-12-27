"""US9116335B2/example-1: zoom lens, 11 elements, 5.16 to 80.25 mm, f/3.2 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d18, d21
    1: (5.16, 3.2, 0.26, 21.41, 7.86, 6.12),
    2: (27.77, 4.7, 18.88, 3.22, 6.62, 15.91),
    3: (80.25, 5.7, 28.84, 0.12, 24.49, 6.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.170439, -4.48101e-04, 9.86364e-06, -5.19319e-07, 2.10602e-08, -5.13815e-10),
    11: (-13.0221, -1.37531e-04, 1.15085e-06, 2.02231e-07, -6.22681e-09, -1.31485e-10),
    12: (0.400175, -1.11147e-03, -9.23126e-06, 1.7688e-07, -3.25275e-07, 5.29989e-08),
    13: (-22.8521, 2.76524e-04, 3.56901e-05, 1.02905e-05, -1.38856e-06, 1.77055e-07),
    15: (2.26273, 6.91787e-04, 1.16931e-04, -1.38331e-05, 5.39652e-07, 4.14911e-08),
    16: (0.552854, 2.52484e-03, -6.59302e-05, -2.37895e-06, -1.08694e-06, 8.35014e-08),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (57.203, 1.0, (1.85478, 24.8)),  # 1
        (31.937, 2.9, (1.497, 81.5)),
        (7050.531, 0.2, None),
        (27.745, 2.2, (1.6968, 55.5)),
        (95.755, d5, None),  # 5
        (63.64, 0.65, (1.6968, 55.5)),
        (7.016, 3.9, None),
        (-18.939, 0.5, (1.48749, 70.2)),
        (8.13, 0.2, None),
        (7.244, 1.9, (1.6355, 23.9)),  # 10
        (20.224, d11, None),
        (5.035, 1.5, (1.58313, 59.4)),
        (10.904, 0.58, None),
        (INF, 0.0, None),  # 14: stop
        (14.053, 0.7, (1.60737, 27)),  # 15
        (5.364, 0.6, None),
        (7.564, 1.4, (1.51823, 58.9)),
        (-490.347, d18, None),
        (18.981, 1.85, (1.7725, 49.6)),
        (-23.994, 0.5, (1.80518, 25.4)),  # 20
        (151.56, d21, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.79, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9116335B2/example-1")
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
    # From surface 21, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[20:-1])
    )
print(json.dumps(out))
