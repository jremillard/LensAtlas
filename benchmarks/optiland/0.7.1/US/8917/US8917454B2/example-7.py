"""US8917454B2/example-7: zoom lens, 5 elements, 5.72 to 16.17 mm, f/3.89 to 5.75. Optiland 0.7.1.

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
    1: (5.72, 3.89, 20.0, 6.49),
    2: (16.17, 5.75, 1.83, 15.46),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-2.0811935, 4.3272719e-03, -4.2857861e-05, 2.3062689e-04, -1.8928364e-04, 3.2687844e-05, -1.0060948e-06, -9.5335465e-08, 1.3286261e-08, -3.8298597e-09, 3.0048861e-10),
    2: (0.0203659, 5.4136153e-03, 1.5082152e-04, -3.2067687e-04, 2.7760459e-04, -1.1233959e-04, 1.0797904e-06, 3.6438306e-06, 3.2779959e-08, -4.9795892e-08, -2.7347167e-09),
    4: (-10.9999998, -3.7249806e-04, 3.4398311e-04, -2.2042963e-04, 1.8002703e-04, -4.9608384e-05, 2.2736031e-06, 6.5195038e-07, -1.77142e-08, -9.7665994e-09, 4.9605321e-10),
    6: (-10.999995, -5.5332616e-04, 1.8242776e-03, -2.0928049e-04, -6.7421392e-05, -1.3914226e-04, 1.9933839e-06, 5.7023153e-05, -1.6279035e-05, 0.0, 0.0),
    8: (-9.971776, 3.5991365e-03, -6.3730419e-03, 2.7081788e-03, -6.7182605e-05, -7.6057549e-05, -2.9960225e-05, -2.9594302e-05, 1.6328799e-05, 0.0, 0.0),
    9: (-8.5814454, 3.0072551e-03, -1.5107032e-03, 1.583939e-03, -1.5144796e-04, 1.2336942e-05, -1.5306404e-05, -6.0435965e-05, 2.3527669e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-45.8176, 1.1, (1.53389, 56)),  # 1
        (5.6, 2.45, None),
        (8.5623, 1.55, (1.63355, 23.6)),
        (13.702, d4, None),
        (INF, 0.4, None),  # 5: stop
        (8.2531, 2.03, (1.53389, 56)),
        (-32.301, 0.6, None),
        (25.7176, 0.8, (1.63355, 23.6)),
        (6.1403, 0.5, None),
        (-237.3935, 1.2, (1.53389, 56)),  # 10
        (-6.0684, d11, None),
        (INF, 0.8, (1.5168, 64.2)),
        (INF, 7.25, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8917454B2/example-7")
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
