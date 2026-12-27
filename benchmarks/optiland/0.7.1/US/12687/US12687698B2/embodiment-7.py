"""US12687698B2/embodiment-7: wide-angle lens, 7 elements, 1.09 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.09 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.8403, 0.869, (1.552, 63.4)),  # 1
    (3.4816, 2.403, None),
    (32.8064, 0.6, (1.651, 55.9)),
    (2.4466, 3.189, None),
    (-1.5574, 0.499, (1.544, 56)),  # 5
    (-1.7812, 0.0, None),
    (INF, 0.091, None),
    (3.2112, 1.507, (1.757, 47.7)),
    (-8.3486, 1.008, None),
    (INF, -0.011, None),  # 10: stop
    (7.8561, 0.2, (1.669, 19.5)),
    (1.9121, 0.06, None),
    (1.9172, 1.002, (1.544, 56)),
    (-1.6929, -0.25, None),
    (INF, 0.287, None),  # 15
    (-13.7675, 0.308, (1.669, 19.5)),
    (4.2501, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.843, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (4.42644, -3.5346436e-05, 4.3390188e-05, -4.9948229e-06, 2.4933642e-07, -6.7549913e-09, 1.0558103e-10, -9.0613375e-13, 3.3553165e-15, 0.0, 0.0, 0.0),
    2: (-0.496063, -1.8729855e-03, 5.1055033e-04, -1.0995026e-04, 2.0724704e-05, -1.9564945e-06, 6.712202e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (11.8887, -8.6784637e-03, 6.8269969e-03, -2.1855654e-03, 3.5261292e-04, -3.1486361e-05, 1.494726e-06, -2.9569239e-08, 0.0, 0.0, 0.0, 0.0),
    4: (-0.0603386, -2.9185867e-03, 5.9664767e-03, 9.6998014e-04, -2.0024769e-03, 6.207021e-04, -8.010224e-05, 3.7184729e-06, 0.0, 0.0, 0.0, 0.0),
    5: (-4.02964, -9.0514978e-02, 9.187044e-02, -7.0104627e-02, 4.664998e-02, -2.4171629e-02, 9.2948488e-03, -2.5598862e-03, 4.7652682e-04, -5.366307e-05, 2.7552269e-06, 0.0),
    6: (-6.00844, -7.730246e-02, 8.4786648e-02, -7.0417641e-02, 5.4057076e-02, -3.3306019e-02, 1.5700072e-02, -5.4371915e-03, 1.3150495e-03, -2.0631077e-04, 1.8394944e-05, -6.8025174e-07),
    8: (0.0, 1.0468418e-02, -1.0945831e-02, 6.3684827e-03, -2.3458618e-03, 4.8127205e-04, -4.7289906e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -4.1584716e-03, 5.4174775e-03, -3.2031382e-03, 1.1120642e-03, -2.7279444e-04, 2.6365416e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (11.9578, 1.2093026e-02, -4.06219e-02, 1.4698998e-02, -1.9742832e-02, 7.746907e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-28.2364, 5.2367453e-01, -1.7118518e+00, 5.8783534e+00, -1.7025444e+01, 3.5915288e+01, -5.0601079e+01, 4.3850179e+01, -2.0869564e+01, 4.2749681e+00, 0.0, 0.0),
    13: (0.51287, 4.4068213e-03, -1.7211184e-01, 1.3416633e+00, -7.5586177e+00, 2.6904382e+01, -6.0133121e+01, 8.1903487e+01, -6.2255944e+01, 2.0227441e+01, 0.0, 0.0),
    14: (-19.6144, -4.8294752e-01, 1.6179953e+00, -5.0106973e+00, 1.1106541e+01, -1.6625306e+01, 1.5611222e+01, -8.0490742e+00, 1.4664219e+00, 1.9618899e-01, 0.0, 0.0),
    16: (90.0, -2.2629281e-01, 4.1971886e-01, -1.253568e+00, 2.3204301e+00, -2.3925412e+00, 5.3902518e-01, 1.6270595e+00, -1.8149553e+00, 6.188925e-01, 0.0, 0.0),
    17: (-11.902, -2.0781904e-01, 2.7547331e-01, -5.7211283e-01, 1.1818704e+00, -1.9618189e+00, 2.3162806e+00, -1.7655917e+00, 7.6780514e-01, -1.431345e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687698B2/embodiment-7")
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
