"""US12730286B2/example-6: zoom lens, 19 elements, 17.51 to 79 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d8, d13, d19, d24, d30, d32
    1: (17.51, 2.91, 103.18, 21.2, 1.02, 18.53, 1.5, 1.0, 1.0),
    2: (24.01, 2.91, 65.69, 18.31, 3.91, 15.91, 1.6, 3.52, 2.79),
    3: (79.0, 2.91, 1.24, 1.0, 21.22, 1.64, 8.2, 11.19, 16.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.87609e-09, -7.38985e-10, 9.1116e-13, -4.2681e-16, 7.96351e-20, -8.05387e-25),
    2: (-0.818376, -5.81382e-08, -1.40202e-10, -3.00361e-12, 7.45603e-15, -6.49957e-18, 2.20556e-21),
    9: (0.0, -1.70538e-06, -9.30327e-10, 6.44829e-13, 1.69731e-15, -4.19309e-18, 0.0),
    10: (0.0, 2.47908e-06, -6.63787e-10, 1.65371e-13, 3.48892e-15, -5.69885e-18, 0.0),
    25: (0.0, -4.83685e-06, 6.50676e-09, -3.56109e-11, 2.05736e-13, -4.03589e-16, 0.0),
    31: (0.0, 4.67369e-06, 2.69708e-08, -2.44308e-11, 6.23593e-14, 9.21912e-17, 0.0),
    32: (0.0, 5.53075e-06, 2.66515e-08, -3.73036e-12, 2.14846e-14, 3.22441e-16, 0.0),
}  # fmt: skip


def rows(d5, d8, d13, d19, d24, d30, d32):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (375.361, 2.8, (1.76385, 48.5)),  # 1
        (36.584, 20.12, None),
        (-86.409, 1.7, (1.59282, 68.6)),
        (146.182, 5.09, (1.85478, 24.8)),
        (-722.748, d5, None),  # 5
        (INF, 0.25, None),
        (176.394, 2.78, (1.5941, 60.5)),
        (-487.376, d8, None),
        (42.926, 9.87, (1.43875, 94.7)),
        (-169.248, 0.15, None),  # 10
        (82.862, 1.5, (1.92286, 20.9)),
        (60.137, 8.62, (1.59282, 68.6)),
        (-104.581, d13, None),
        (INF, 1.59, None),  # 14: stop
        (263.238, 0.9, (1.95375, 32.3)),  # 15
        (51.608, 3.75, None),
        (-78.895, 0.9, (1.66672, 48.3)),
        (36.023, 3.44, (1.94594, 18)),
        (118.952, d19, None),
        (97.722, 0.95, (1.92286, 20.9)),  # 20
        (25.692, 8.47, (1.59282, 68.6)),
        (-67.808, 0.15, None),
        (40.883, 4.32, (1.76385, 48.5)),
        (-303.456, d24, None),
        (67.635, 0.1, (1.58946, 30.6)),  # 25
        (78.739, 4.32, (1.95906, 17.5)),
        (-60.904, 1.1, (1.77047, 29.7)),
        (25.432, 3.6, None),
        (343.962, 1.1, (2.0509, 26.9)),
        (54.922, d30, None),  # 30
        (40.808, 6.01, (1.497, 81.5)),
        (95.182, d32, None),
        (82.264, 4.44, (1.48749, 70.2)),
        (-314.38, 20.58, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12730286B2/example-6")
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
