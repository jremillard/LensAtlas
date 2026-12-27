"""US10690895B2/example-7: zoom lens, 17 elements, 12.238 to 78.455 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.238, 4.08, 0.6, 35.599, 2.886, 4.455),
    2: (30.963, 4.08, 14.507, 12.43, 9.471, 13.593),
    3: (78.455, 4.079, 39.496, 1.2, 17.007, 14.108),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.1131e-06, 5.6112e-08, -2.297e-10, 3.6374e-13),
    7: (0.0, -2.0193e-05, 3.1058e-08, 2.4791e-10, -1.905e-12),
    14: (0.0, -1.2537e-06, 6.4298e-08, 5.3707e-11, 7.1636e-13),
    15: (0.0, 5.6025e-05, 8.3512e-08, 3.2703e-10, 0.0),
    27: (0.0, -1.261e-05, 1.6806e-08, 3.1468e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (80.0, 2.25, (1.85478, 24.8)),  # 1
        (59.167, 5.626, (1.497, 81.54)),
        (546.31, 0.15, None),
        (51.514, 4.59, (1.497, 81.54)),
        (174.852, d5, None),  # 5
        (-222.088, 1.5, (1.88202, 37.22)),
        (15.586, 8.174, None),
        (-20.946, 1.0, (1.618, 63.4)),
        (41.17, 5.035, (2.00069, 25.46)),
        (-36.009, 3.347, None),  # 10
        (-18.651, 1.0, (1.883, 40.76)),
        (-29.364, d12, None),
        (INF, 1.5, None),  # 13: stop
        (20.1, 4.452, (1.58313, 59.38)),
        (-87.433, 2.452, None),  # 15
        (-179.947, 3.465, (1.497, 81.54)),
        (-22.336, 0.809, None),
        (442.634, 1.0, (1.91082, 35.25)),
        (17.416, 2.402, (1.497, 81.54)),
        (31.167, 1.3, None),  # 20
        (23.658, 1.1, (1.95375, 32.31)),
        (13.218, 5.897, (1.72916, 54.68)),
        (-59.692, d23, None),
        (417.171, 0.9, (1.83481, 42.73)),
        (11.189, 3.042, (1.8081, 22.76)),  # 25
        (18.964, d26, None),
        (65.196, 9.352, (1.497, 81.54)),
        (-16.001, 1.3, (1.90366, 31.32)),
        (-20.29, 15.122, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10690895B2/example-7")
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
