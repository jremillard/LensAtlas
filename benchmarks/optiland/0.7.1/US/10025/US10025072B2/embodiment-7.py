"""US10025072B2/embodiment-7: wide-angle lens, 6 elements, 2.12 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.12 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.039, None),  # 1: stop
    (1.764, 0.309, (1.544, 55.9)),
    (6.813, 0.138, None),
    (-30.623, 0.311, (1.544, 55.9)),
    (-5.211, -0.19, None),  # 5
    (INF, 0.265, None),
    (-15.369, 0.21, (1.66, 20.4)),
    (-21.025, 0.109, None),
    (-1.251, 0.503, (1.544, 55.9)),
    (-0.617, 0.03, None),  # 10
    (-2.315, 0.3, (1.66, 20.4)),
    (-13.185, 0.03, None),
    (0.767, 0.35, (1.544, 55.9)),
    (0.527, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11208, -8.7272e-02, -1.7396e-01, 2.3792e-01, -4.2769e+00, 0.0, 0.0, 0.0),
    3: (-67.961, -2.2576e-01, -1.3368e+00, 2.4798e+00, -1.3105e+01, 0.0, 0.0, 0.0),
    4: (-70.655, -4.1162e-01, 2.0746e-01, -1.2693e+01, 4.3879e+01, -1.0888e+02, 0.0, 0.0),
    5: (-4.9796, -7.2948e-01, -1.0429e-01, -2.2165e+00, 3.0756e+00, -9.2686e-01, 0.0, 0.0),
    7: (-77.49, -1.0077e+00, -5.6722e-01, -5.1437e+00, 2.3541e+01, -2.5822e+01, 8.6298e+00, 0.0),
    8: (-19.667, -1.3796e-01, -1.8547e+00, 2.9833e+00, -1.3726e+00, 4.5341e-02, 6.388e-02, 0.0),
    9: (-9.3054, -4.764e-01, 9.6533e-01, -5.6247e+00, 1.6037e+01, -1.8694e+01, 9.3099e+00, -1.6407e+00),
    10: (-2.0648, -4.3383e-01, 9.4187e-01, -3.2421e+00, 6.3978e+00, -5.3684e+00, 1.99e+00, -2.7281e-01),
    11: (-1.0, 6.8343e-01, -8.6515e-01, 5.3191e-01, -1.9425e-01, 2.3409e-02, 8.1232e-03, -2.0814e-03),
    12: (-1.0, 4.9129e-01, -6.732e-01, 4.7051e-01, -2.055e-01, 5.6487e-02, -8.821e-03, 5.7794e-04),
    13: (-3.9587, -1.2613e-01, -9.7457e-02, 1.2309e-01, -5.1549e-02, 1.0909e-02, -1.1615e-03, 4.7968e-05),
    14: (-3.149, -1.882e-01, 9.391e-02, -4.3243e-02, 1.5783e-02, -3.9139e-03, 5.4103e-04, -3.0044e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10025072B2/embodiment-7")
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
