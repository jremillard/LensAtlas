"""US9207435B2/embodiment-3: miniature camera lens, 5 elements, 4.38 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.38 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.34, None),  # 1: stop
    (1.477, 0.641, (1.565, 56.5)),
    (4.261, 0.068, None),
    (88.658, 0.298, (1.64, 23.3)),
    (9.933, 0.454, None),  # 5
    (15.519, 0.277, (1.64, 23.3)),
    (19.096, 0.614, None),
    (-9.343, 0.454, (1.64, 23.3)),
    (31.023, 0.07, None),
    (2.114, 0.96, (1.544, 55.9)),  # 10
    (1.791, 0.467, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.020278, -1.4081e-02, 4.9139e-02, -1.3212e-01, 1.3728e-01, -6.0392e-02, -1.5846e-02, 0.0),
    3: (-1.0, -7.7574e-02, -1.6275e-01, 3.9487e-01, -5.4528e-01, 3.8516e-01, -1.1345e-01, 0.0),
    4: (-30.0, -7.7381e-02, 2.2018e-02, 2.6434e-01, -4.5453e-01, 3.6349e-01, -1.0088e-01, 0.0),
    5: (-21.697, 1.3829e-02, 1.3812e-01, 2.2852e-02, -7.8202e-03, -5.5523e-02, 8.8655e-02, 0.0),
    6: (-27.593, -1.1412e-01, -1.2949e-01, -3.7855e-02, 8.0308e-01, -1.6451e+00, 1.3638e+00, -4.1265e-01),
    7: (-30.0, -1.039e-01, -6.9892e-03, -2.9606e-01, 7.4589e-01, -8.3227e-01, 4.4668e-01, -9.0324e-02),
    8: (-29.883, 2.1898e-01, -3.4318e-01, 2.6654e-01, -1.5062e-01, 4.7942e-02, -8.104e-03, 7.6076e-04),
    9: (-1.0, 8.0897e-02, -8.9792e-02, 4.0883e-02, -1.4707e-02, 3.8281e-03, -5.6234e-04, 3.4025e-05),
    10: (-2.4083, -2.4569e-01, 1.1766e-01, -3.4367e-02, 6.5144e-03, -7.6579e-04, 5.0754e-05, -1.457e-06),
    11: (-3.9058, -1.189e-01, 5.1263e-02, -1.8462e-02, 4.3844e-03, -6.1857e-04, 4.6043e-05, -1.3743e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207435B2/embodiment-3")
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
