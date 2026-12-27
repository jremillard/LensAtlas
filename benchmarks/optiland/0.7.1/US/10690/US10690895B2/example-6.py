"""US10690895B2/example-6: zoom lens, 16 elements, 12.239 to 98.02 mm, f/4.06 to 4.08. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25
    1: (12.239, 4.058, 0.6, 38.318, 2.5, 7.119),
    2: (34.633, 4.064, 18.176, 13.608, 10.701, 18.3),
    3: (98.02, 4.078, 46.14, 1.0, 23.133, 16.778),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -4.9802e-06, 2.743e-08, -4.5015e-12),
    7: (0.0, -3.0291e-05, -9.0575e-08, -8.4857e-10),
    11: (0.0, 9.7473e-06, -5.3009e-08, -9.7378e-11),
    12: (0.0, -4.8913e-06, -8.0015e-08, 4.0951e-12),
    14: (0.0, -1.1749e-05, -2.4832e-09, -4.736e-11),
    15: (0.0, 1.8806e-05, 6.4442e-09, 1.5e-11),
    21: (0.0, -1.0679e-05, 1.0015e-09, 0.0),
    22: (0.0, 8.1649e-06, 0.0, 0.0),
    28: (0.0, 6.2872e-06, -2.3159e-08, 3.1313e-11),
}  # fmt: skip


def rows(d5, d12, d22, d25):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (76.71, 2.2, (1.85478, 24.8)),  # 1
        (58.604, 5.389, (1.497, 81.61)),
        (635.668, 0.15, None),
        (56.439, 3.626, (1.497, 81.61)),
        (140.492, d5, None),  # 5
        (200.0, 1.8, (1.7432, 49.34)),
        (12.374, 8.85, None),
        (-20.267, 1.2, (1.497, 81.61)),
        (-332.236, 3.198, (1.85478, 24.8)),
        (-23.822, 1.064, None),  # 10
        (-17.262, 1.2, (1.7432, 49.34)),
        (-36.569, d12, None),
        (INF, 1.5, None),  # 13: stop
        (20.06, 4.952, (1.58313, 59.38)),
        (-155.822, 1.782, None),  # 15
        (34.309, 4.568, (1.48749, 70.23)),
        (-46.826, 0.417, None),
        (173.112, 1.0, (1.91082, 35.25)),
        (12.971, 4.545, (1.497, 81.61)),
        (41.229, 1.0, None),  # 20
        (24.835, 4.551, (1.497, 81.61)),
        (-41.414, d22, None),
        (158.7, 1.0, (1.883, 40.8)),
        (12.593, 2.082, (1.89286, 20.36)),
        (18.843, d25, None),  # 25
        (38.408, 1.4, (1.92286, 18.9)),
        (32.34, 6.75, (1.497, 81.61)),
        (-31.711, 15.32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10690895B2/example-6")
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
