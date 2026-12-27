"""US9256054B2/embodiment-5: miniature camera lens, 6 elements, 2.83 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.83 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.21, 0.349, (1.514, 56.8)),  # 1
    (1.204, 0.11, None),
    (INF, -0.03, None),  # 3: stop
    (1.253, 0.359, (1.544, 55.9)),
    (3.003, 0.05, None),  # 5
    (5.208, 0.238, (1.64, 23.3)),
    (2.93, 0.126, None),
    (2.971, 0.25, (1.544, 55.9)),
    (20.164, 0.306, None),
    (-148.368, 0.235, (1.64, 23.3)),  # 10
    (37.652, 0.133, None),
    (1.131, 0.436, (1.544, 55.9)),
    (0.87, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.384, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.14455, -7.4529e-02, 2.4281e-01, -9.7674e-01, 1.5557e+00, -1.052e-02, -1.7343e+00, 0.0),
    2: (-1.405, -1.6598e-01, -3.3473e-01, 5.8817e-01, -1.4064e+00, -7.4048e+00, 9.3588e+00, 0.0),
    4: (-2.0799, -1.2951e-01, -2.2297e-01, -1.1745e+00, -1.5924e+00, 1.4306e+00, -1.1443e+01, 0.0),
    5: (-29.234, -3.4622e-01, 4.9113e-01, -3.9583e+00, 1.8404e+00, 8.2764e+00, -4.6942e+00, 0.0),
    6: (4.0706, -6.2454e-01, 1.1132e+00, -1.4033e+00, -3.7761e+00, 1.8735e+01, -1.7499e+01, 0.0),
    7: (-69.438, -1.0534e-01, 1.0788e-01, -1.4487e+00, 9.4391e+00, -2.0111e+01, 1.2839e+01, 0.0),
    8: (13.38, -1.2007e-01, -1.0428e+00, 4.513e+00, -1.0438e+01, -6.5589e-01, 3.3589e+01, -3.7639e+01),
    9: (-7.6604, 4.0322e-02, -7.6629e-01, 2.5959e+00, -5.3092e+00, 4.8891e+00, -1.4367e+00, 0.0),
    10: (-50.0, 2.5459e-01, -1.3752e+00, 5.118e+00, -1.8889e+01, 3.8222e+01, -3.9133e+01, 1.5601e+01),
    11: (-25.5, -2.7575e-01, 1.7027e+00, -5.5676e+00, 8.9698e+00, -8.082e+00, 3.8347e+00, -7.3484e-01),
    12: (-12.867, -4.6077e-01, 2.7997e-01, -6.9088e-02, 1.6642e-03, 3.978e-03, -5.9331e-04, -9.6263e-05),
    13: (-5.9134, -2.3826e-01, 1.2e-01, -4.1027e-02, 5.5223e-03, 1.965e-04, -6.2353e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9256054B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
