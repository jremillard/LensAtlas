"""US9013804B2/example-5: zoom lens, 5 elements, 7.03 to 26.51 mm, f/4.23 to 7.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (7.03, 4.23, 26.06, 2.99),
    2: (26.51, 7.61, 1.51, 20.34),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-2.6458977, 2.8142145e-03, -7.2552861e-04, 1.7358227e-04, 2.7645409e-05, -1.6170186e-05, -1.5964432e-06, 7.3680175e-07, 2.4135653e-08, -1.733747e-08, 1.0664384e-09),
    2: (-0.0680688, 4.4127578e-04, 2.0982359e-03, -1.1062131e-03, 4.0232515e-04, -7.2077902e-05, -2.3499994e-06, 8.5730493e-07, 7.0838348e-08, 1.9148783e-08, -4.6716157e-09),
    4: (-1.2414049, 4.55234e-04, -1.3527207e-03, 5.978506e-04, -1.3070151e-04, -1.5575544e-06, 3.9794835e-06, -2.1469406e-08, -4.393154e-08, -1.2595477e-08, 1.8653649e-09),
    6: (-6.0081934, -3.1925737e-04, 3.9192479e-03, -1.1881014e-03, 2.7832126e-04, 3.2414928e-05, -8.8720642e-06, -1.1316509e-05, 2.7056914e-06, 0.0, 0.0),
    8: (-0.1803562, -3.8724044e-04, 1.345715e-04, 1.0055061e-03, -4.2358042e-04, -1.3184506e-04, 1.2644299e-05, 3.8609265e-05, -7.8246098e-06, 0.0, 0.0),
    9: (-1.7906543, -7.5996411e-04, 2.1507398e-03, 5.0465063e-04, -4.9267245e-04, -4.9629881e-05, 2.7168429e-05, 1.8777243e-05, -2.338301e-06, 0.0, 0.0),
    10: (-2.4239776, 8.7753915e-04, -9.2007017e-04, 1.2758839e-04, -1.7949389e-05, -2.3400204e-05, -1.0941685e-05, -2.0145669e-06, 4.8954667e-06, 0.0, 0.0),
    11: (-2.9843878, 1.8519228e-03, -1.68176e-03, 2.3937996e-04, -8.3240926e-06, -2.0415758e-05, -4.9029563e-06, 1.6140442e-06, 1.4731184e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (667.9493, 1.7, (1.53389, 56)),  # 1
        (5.9189, 2.63, None),
        (13.0877, 1.8, (1.63355, 23.6)),
        (25.081, d4, None),
        (INF, 0.4, None),  # 5: stop
        (6.2673, 2.95, (1.53389, 56)),
        (-15.2975, 0.15, None),
        (-39.2059, 1.5, (1.63355, 23.6)),
        (13.2578, 3.87, None),
        (-9.4558, 1.34, (1.53389, 56)),  # 10
        (-7.9513, d11, None),
        (INF, 0.8, (1.5168, 64.2)),
        (INF, 9.04, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9013804B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
