"""US10466444B2/embodiment-9: miniature camera lens, 6 elements, 6.17 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.17 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.775, None),  # 1: stop
    (1.884, 1.033, (1.544, 56)),
    (31.571, 0.06, None),
    (6.214, 0.22, (1.614, 26)),
    (2.833, 0.084, None),  # 5
    (3.791, 0.608, (1.544, 56)),
    (9.229, 0.324, None),
    (6.006, 0.25, (1.614, 26)),
    (2.155, 1.208, None),
    (-12.297, 0.26, (1.566, 37.4)),  # 10
    (4.673, 0.064, None),
    (6.834, 0.699, (1.681, 18.6)),
    (-68.086, 0.3, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.54, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.10731, 2.2855e-03, -1.2753e-02, 1.3528e-02, -6.2744e-03, 1.0525e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-99.0, -1.2737e-01, 2.7576e-01, -2.1697e-01, 8.0244e-02, -1.1345e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-42.12, -1.822e-01, 3.9382e-01, -3.2609e-01, 1.3157e-01, -2.104e-02, 0.0, 0.0, 0.0, 0.0),
    5: (2.1118, 3.966e-02, -1.4234e-01, 2.2227e-01, -1.1443e-01, 1.6522e-02, 0.0, 0.0, 0.0, 0.0),
    6: (6.5986, 1.8839e-01, -3.92e-01, 4.5822e-01, -2.2476e-01, 3.5129e-02, 0.0, 0.0, 0.0, 0.0),
    7: (33.295, 5.236e-02, -1.6244e-01, 2.5173e-01, -1.9198e-01, 4.9438e-02, 0.0, 0.0, 0.0, 0.0),
    8: (23.688, -1.1649e-01, -9.3353e-02, 3.1781e-01, -4.2474e-01, 2.2556e-01, -4.2388e-02, 0.0, 0.0, 0.0),
    9: (2.4534, -1.2135e-01, 7.3983e-03, 1.7396e-01, -3.2382e-01, 2.4477e-01, -6.9097e-02, 0.0, 0.0, 0.0),
    10: (-35.299, -1.017e-01, -3.3484e-01, 7.3029e-01, -7.641e-01, -1.3017e-01, 1.1689e+00, -1.1711e+00, 4.8696e-01, -7.2743e-02),
    11: (-2.3095, 8.4302e-02, -5.8593e-01, 1.0048e+00, -1.2482e+00, 1.073e+00, -5.9984e-01, 2.0528e-01, -3.9297e-02, 3.2923e-03),
    12: (-1.0, 8.8554e-02, -2.009e-01, 1.8567e-01, -1.0578e-01, 4.6703e-02, -1.7842e-02, 4.937e-03, -7.7389e-04, 4.9951e-05),
    13: (-1.0, -6.0277e-02, 3.9618e-02, -2.7877e-02, 2.1832e-02, -1.0682e-02, 2.6512e-03, -3.0218e-04, 7.808e-06, 8.88e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466444B2/embodiment-9")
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
