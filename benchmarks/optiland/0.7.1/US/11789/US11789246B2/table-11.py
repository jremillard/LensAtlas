"""US11789246B2/table-11: zoom lens, 10 elements, 9.38 to 24.48 mm, f/1.86 to 2.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d15, d17, d19, d21
    1: (9.38, 1.86, 33.01, 6.657, 2.696, 7.976, 6.827, 1.991198),
    2: (15.16, 2.38, 18.064, 0.798, 6.57, 11.448, 6.827, 1.989752),
    3: (24.48, 2.94, 4.518, 1.217, 12.337, 16.533, 7.124, 1.988543),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.929, 1.658e-05, 2.222e-08, 3.902e-11, -4.443e-14),
    4: (0.0, 1.081e-05, 6.893e-09, 3.858e-11, -2.974e-14),
    8: (-0.195, -4.971e-06, 1.821e-08, 0.0, 0.0),
    9: (0.0, 1.321e-05, 9.53e-09, 0.0, 0.0),
    15: (0.0, 1.19e-05, 5.55e-08, -4.859e-10, 2.837e-12),
    16: (0.0, 9.045e-06, 2.238e-07, 0.0, 0.0),
    17: (0.0, 1.927e-05, 2.308e-07, -5.111e-10, 4.618e-12),
    18: (0.0, -4.452e-06, 1.587e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d7, d15, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (89.239, 1.88, (1.6935, 53.2)),  # 1
        (12.699, 12.475, None),
        (-54.916, 1.389, (1.5891, 61.1)),
        (59.14, 0.358, None),
        (32.753, 3.4, (2.0007, 25.5)),  # 5
        (102.675, d6, None),
        (INF, d7, None),  # 7: stop
        (20.263, 4.216, (1.7433, 49.3)),
        (-176.689, 2.733, None),
        (29.309, 3.264, (1.5932, 67.9)),  # 10
        (-58.729, 0.952, (1.738, 32.3)),
        (15.058, 3.672, None),
        (25.588, 0.952, (1.7283, 28.4)),
        (19.04, 4.216, (1.4971, 81.5)),
        (-24.342, d15, None),  # 15
        (-192.356, 1.174, (1.7433, 49.3)),
        (45.297, d17, None),
        (33.938, 3.689, (1.7738, 47.2)),
        (-310.68, d19, None),
        (INF, 2.888, (1.5168, 63.8)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11789246B2/table-11")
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
