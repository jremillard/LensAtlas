"""US11143845B2/embodiment-5: miniature camera lens, 7 elements, 6.01 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.01 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.665, None),  # 1: stop
    (1.771, 0.812, (1.545, 56.1)),
    (3.981, 0.205, None),
    (10.393, 0.28, (1.669, 19.4)),
    (3.936, 0.209, None),  # 5
    (INF, -0.113, None),
    (3.405, 0.51, (1.544, 56)),
    (11.496, 0.343, None),
    (68.754, 0.35, (1.669, 19.4)),
    (18.42, 0.465, None),  # 10
    (7.815, 0.36, (1.544, 56)),
    (11.561, 0.681, None),
    (-8.489, 0.723, (1.669, 19.4)),
    (-6.09, 0.171, None),
    (-2.432, 0.42, (1.534, 55.9)),  # 15
    (-61.584, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.368, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.2532, -1.456e-02, 3.2113e-02, -6.3976e-02, 6.8327e-02, -4.2934e-02, 1.4422e-02, -2.0593e-03, 0.0, 0.0),
    3: (5.6663, -5.9826e-03, 1.2143e-02, -2.5787e-03, -1.9615e-02, 1.7788e-02, -3.6045e-03, 0.0, 0.0, 0.0),
    4: (-90.0, -9.7509e-03, 7.0567e-02, -9.0794e-02, 5.6994e-02, -1.1059e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-23.734, -3.0283e-02, 2.0907e-01, -4.2235e-01, 5.556e-01, -4.5342e-01, 2.1948e-01, -4.5869e-02, 0.0, 0.0),
    7: (0.0, -7.2251e-02, 9.2527e-02, -6.9268e-02, -1.1955e-02, 5.4699e-02, -2.7092e-02, 3.9615e-03, 0.0, 0.0),
    8: (0.0, -4.4353e-02, 2.5493e-02, -3.7875e-02, 2.0355e-02, -1.0329e-02, 2.8425e-03, -5.0783e-05, 0.0, 0.0),
    9: (-73.82, -8.267e-02, -1.058e-01, 2.9202e-01, -4.354e-01, 3.2812e-01, -1.2667e-01, 1.9338e-02, 0.0, 0.0),
    10: (-1.0, -8.0883e-02, -2.3643e-02, 7.6328e-02, -8.4542e-02, 4.494e-02, -1.0561e-02, 8.7654e-04, 0.0, 0.0),
    11: (-1.0, -4.3281e-02, -4.4555e-02, 3.2134e-02, -1.1492e-02, 1.152e-03, 2.0445e-04, -3.2618e-05, 0.0, 0.0),
    12: (-81.133, -1.6512e-03, -4.4992e-02, 2.8672e-02, -8.5e-03, 1.3472e-03, -1.0922e-04, 3.4468e-06, 0.0, 0.0),
    13: (-1.0, -2.6368e-02, -1.0061e-02, 3.0107e-03, -2.1342e-04, 1.0288e-04, -3.7438e-05, 5.2928e-06, -3.35e-07, 7.9911e-09),
    14: (-10.966, -8.0659e-03, -2.5012e-02, 1.1951e-02, -2.7436e-03, 3.1468e-04, -9.9919e-06, -1.2431e-06, 1.171e-07, -2.8223e-09),
    15: (-2.0419, 1.075e-02, -1.6984e-02, 8.0264e-03, -1.7909e-03, 2.3291e-04, -1.8747e-05, 9.2285e-07, -2.5461e-08, 3.0047e-10),
    16: (21.091, -2.4657e-02, 1.4653e-02, -5.9374e-03, 1.3648e-03, -1.9063e-04, 1.6581e-05, -8.806e-07, 2.6265e-08, -3.3859e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11143845B2/embodiment-5")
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
