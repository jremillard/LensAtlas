"""US10520705B2/embodiment-5: miniature camera lens, 6 elements, 4.54 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.54 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.58, None),  # 1: stop
    (1.636, 0.798, (1.535, 56.3)),
    (7.82, 0.079, None),
    (47.814, 0.215, (1.656, 21.3)),
    (5.29, 0.268, None),  # 5
    (INF, 0.1, None),
    (7.468, 0.279, (1.607, 26.6)),
    (5.516, 0.17, None),
    (16.074, 0.287, (1.584, 28.2)),
    (22.108, 0.39, None),  # 10
    (6.0, 0.709, (1.534, 55.9)),
    (-3.63, 0.502, None),
    (18.638, 0.372, (1.534, 55.9)),
    (1.507, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.437, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.2502, 1.03e-02, -1.2126e-02, 4.5479e-02, -5.8717e-02, 3.8579e-02, -1.0573e-02, 0.0, 0.0, 0.0),
    3: (0.0, -7.6834e-02, 1.0288e-01, -7.5484e-02, 2.5658e-02, -4.0267e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, -9.1279e-02, 2.3156e-01, -2.2088e-01, 1.2292e-01, -3.733e-02, 7.7739e-03, 0.0, 0.0, 0.0),
    5: (10.348, -6.5902e-02, 3.8622e-01, -8.2699e-01, 1.1755e+00, -9.0337e-01, 2.9732e-01, 0.0, 0.0, 0.0),
    7: (40.191, -1.4666e-01, 1.5987e-01, -4.0606e-01, 5.1347e-01, -3.7576e-01, 1.1588e-01, 0.0, 0.0, 0.0),
    8: (9.8028, -1.5007e-01, 9.8558e-02, -1.0049e-01, 4.0813e-02, -2.5648e-02, 1.2645e-02, 0.0, 0.0, 0.0),
    9: (54.942, -1.2843e-01, -8.8742e-02, 3.7711e-01, -4.0443e-01, 1.9242e-01, -3.5763e-02, 0.0, 0.0, 0.0),
    10: (-43.592, -1.3195e-01, -4.2173e-03, 7.6027e-02, -2.3258e-02, -8.7382e-03, 5.1552e-03, -6.6783e-04, 0.0, 0.0),
    11: (0.2208, 1.7865e-02, -8.284e-02, 6.3968e-02, -2.9323e-02, 7.9033e-03, -1.198e-03, 9.3451e-05, -2.7564e-06, -1.7344e-08),
    12: (-24.841, 5.2746e-02, -5.963e-02, 3.2276e-02, -8.4864e-03, 3.2128e-04, 3.9709e-04, -1.0588e-04, 1.13e-05, -4.5256e-07),
    13: (5.6277, -2.3303e-01, 1.0761e-01, -2.6789e-02, 4.9242e-03, -8.4189e-04, 1.2475e-04, -1.2586e-05, 7.1129e-07, -1.6816e-08),
    14: (-6.8436, -1.3799e-01, 7.1182e-02, -2.5914e-02, 6.7396e-03, -1.2417e-03, 1.5423e-04, -1.2075e-05, 5.3492e-07, -1.0211e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-5")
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
