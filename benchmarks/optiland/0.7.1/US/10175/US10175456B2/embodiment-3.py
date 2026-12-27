"""US10175456B2/embodiment-3: miniature camera lens, 6 elements, 5.05 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.05 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.54, None),  # 1: stop
    (1.238, 0.744, (1.544, 55.9)),
    (12.996, 0.195, None),
    (-3.846, 0.21, (1.66, 20.4)),
    (8.836, 0.113, None),  # 5
    (2.965, 0.24, (1.544, 55.9)),
    (3.406, 0.94, None),
    (-17.762, 0.25, (1.66, 20.4)),
    (21.874, 0.16, None),
    (-2.019, 0.277, (1.544, 55.9)),  # 10
    (-3.576, 0.073, None),
    (-18.26, 0.7, (1.66, 20.4)),
    (-13.778, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.311, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.29491, 1.9821e-02, 2.038e-03, 3.7921e-02, -4.0955e-02, 3.2568e-02, 0.0, 0.0),
    3: (90.0, 7.1345e-02, 6.1649e-02, -2.4561e-01, 4.0071e-01, -2.4713e-01, 0.0, 0.0),
    4: (-39.686, 3.3661e-01, -4.1403e-01, 5.5608e-01, -3.3912e-01, -9.9135e-02, 0.0, 0.0),
    5: (34.928, 2.6993e-01, 6.8333e-03, -2.7816e-01, 2.0086e+00, -1.8982e+00, 0.0, 0.0),
    6: (-85.381, 3.4788e-02, -3.7715e-01, 1.3738e+00, -5.36e-01, -4.8671e-01, 0.0, 0.0),
    7: (1.0341, -1.7544e-01, 5.1046e-01, -8.0723e-01, 1.5093e+00, -1.0378e+00, 0.0, 0.0),
    8: (20.024, -3.8486e-01, 3.6045e-01, -6.8416e-01, 6.8026e-01, -3.4679e-01, 8.2347e-02, 0.0),
    9: (-20.642, -5.3968e-01, 6.4155e-01, -5.8771e-01, 3.4634e-01, -1.0798e-01, 1.3404e-02, 0.0),
    10: (-11.16, -4.0499e-01, 6.0911e-01, -4.2311e-01, 1.4101e-01, -1.9129e-02, 4.4604e-04, 0.0),
    11: (-39.027, 4.5015e-02, -2.6138e-01, 3.0086e-01, -1.5496e-01, 3.6473e-02, -3.1809e-03, 0.0),
    12: (75.376, 1.3953e-03, -2.2789e-01, 2.9621e-01, -1.6612e-01, 4.8e-02, -7.0116e-03, 4.1144e-04),
    13: (-89.463, -1.3305e-01, 9.1354e-02, -5.1151e-02, 2.0536e-02, -5.1334e-03, 6.8421e-04, -3.6282e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175456B2/embodiment-3")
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
