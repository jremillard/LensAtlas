"""US10690895B2/example-8: zoom lens, 17 elements, 12.239 to 98.018 mm, f/2.88 to 4.04. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d12, d24, d27
    1: (12.239, 2.878, 0.6, 36.886, 2.5, 7.702),
    2: (34.633, 3.86, 19.6, 12.427, 12.333, 16.817),
    3: (98.018, 4.043, 49.206, 1.0, 25.231, 16.902),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.7203e-06, 1.7291e-08, -4.1594e-12, 0.0),
    7: (0.0, -2.4489e-05, -9.9069e-08, -3.5578e-10, -1.9169e-12),
    11: (0.0, 6.7356e-06, -1.6986e-08, -1.4198e-11, 0.0),
    12: (0.0, -7.1761e-06, -4.9345e-08, 0.0, 0.0),
    14: (0.0, -7.8682e-06, -1.6447e-08, 8.3392e-11, -6.661e-13),
    15: (0.0, 1.6823e-05, -4.5088e-09, 5.1032e-11, -5.4726e-13),
    23: (0.0, -5.6e-06, -9.0015e-10, 0.0, 0.0),
    24: (0.0, 1.0524e-05, 1.6467e-10, -2.3347e-11, 0.0),
    30: (0.0, 1.08e-05, -2.468e-08, 4.9501e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d24, d27):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (88.362, 2.2, (1.85478, 24.8)),  # 1
        (65.713, 5.265, (1.497, 81.61)),
        (804.941, 0.15, None),
        (56.711, 4.04, (1.497, 81.61)),
        (150.833, d5, None),  # 5
        (200.0, 1.8, (1.7432, 49.34)),
        (12.446, 9.25, None),
        (-21.103, 1.2, (1.497, 81.61)),
        (-346.622, 3.486, (1.85478, 24.8)),
        (-22.905, 1.035, None),  # 10
        (-17.268, 1.2, (1.7432, 49.34)),
        (-42.882, d12, None),
        (INF, 1.5, None),  # 13: stop
        (21.818, 4.671, (1.58313, 59.38)),
        (-222.346, 1.854, None),  # 15
        (32.622, 4.522, (1.48749, 70.23)),
        (-60.155, 0.3, None),
        (70.858, 1.0, (1.91082, 35.25)),
        (13.249, 4.365, (1.51823, 58.9)),
        (32.193, 1.0, None),  # 20
        (22.863, 1.0, (1.74077, 27.79)),
        (17.843, 0.2, None),
        (17.993, 5.711, (1.497, 81.61)),
        (-41.482, d24, None),
        (766.427, 1.0, (1.883, 40.8)),  # 25
        (13.824, 2.028, (1.89286, 20.36)),
        (21.179, d27, None),
        (34.859, 1.4, (1.92286, 18.9)),
        (30.846, 6.759, (1.497, 81.61)),
        (-31.743, 15.319, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10690895B2/example-8")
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
