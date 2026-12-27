"""US12044829B2/embodiment-4: wide-angle lens, 7 elements, 4.86 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.86 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.6438, 0.292, (1.686, 18.4)),  # 1
    (-7.6528, 0.402, None),
    (INF, -0.382, None),  # 3: stop
    (2.0249, 0.59, (1.544, 56)),
    (3.6829, 0.461, None),  # 5
    (-102.0408, 0.298, (1.587, 28.3)),
    (16.9277, -0.084, None),
    (INF, 0.134, None),
    (33.7024, 0.825, (1.544, 56)),
    (-2.8157, 0.6, None),  # 10
    (-2.8941, 0.33, (1.679, 18.4)),
    (-4.946, 0.424, None),
    (7.4471, 0.855, (1.544, 56)),
    (-7.0228, 0.492, None),
    (4.3913, 0.517, (1.544, 56)),  # 15
    (1.4254, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (-74.9043, 2.64774773e-02, -3.3331889e-03, 3.9058919e-03, -2.09854541e-03, 5.32671722e-04, -4.98225602e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-43.0649, 3.94825773e-02, -4.62263042e-03, 5.74066907e-03, -3.28583785e-03, 8.91157473e-04, -6.56129442e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.579438, -4.13307979e-02, 5.63944507e-02, -5.64618069e-02, 4.90026363e-02, -2.70070649e-02, 8.01683194e-03, -8.12443417e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.70710907e-02, 6.02753256e-03, 8.42045799e-03, -9.44566241e-03, 4.7939375e-03, -1.07523244e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -5.13626518e-02, -8.09750344e-03, 2.62322832e-02, -5.69755135e-02, 5.06931694e-02, -2.1796199e-02, 2.85878933e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -6.40982488e-02, 1.72932827e-02, -2.01895452e-02, 1.32587422e-02, -3.75883191e-04, -2.47379162e-03, 5.97622453e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -4.7213282e-02, 1.87183526e-02, -3.68727929e-02, 3.57354224e-02, -1.80435294e-02, 5.19195438e-03, -6.39813823e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -2.89513571e-02, -1.65305012e-02, 3.16366228e-02, -3.40429475e-02, 2.00116143e-02, -6.33012784e-03, 8.60751365e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -9.21610245e-02, 8.33399561e-02, -7.2016186e-02, 6.43434488e-02, -3.5691846e-02, 1.12354839e-02, -1.85745102e-03, 1.23471715e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -7.85076835e-02, 6.47535539e-02, -6.15231789e-02, 5.34916836e-02, -2.8014193e-02, 8.68684708e-03, -1.56416077e-03, 1.48890026e-04, -5.64668519e-06, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 3.17071783e-02, -8.52737122e-03, -2.98276108e-02, 3.56445465e-02, -2.32687871e-02, 1.00506482e-02, -2.9628501e-03, 5.93340221e-04, -7.89888913e-05, 6.67592855e-06, -3.23890834e-07, 6.86566676e-09, 0.0),
    14: (0.0, 1.17308932e-01, -3.54671265e-02, -4.50989845e-03, 6.70774456e-03, -2.45171281e-03, 5.20937588e-04, -7.28429675e-05, 6.91245976e-06, -4.41827799e-07, 1.82304248e-08, -4.38391112e-10, 4.66015397e-12, 0.0),
    15: (0.0, -6.40746672e-02, -1.12164635e-03, 1.6308914e-02, -1.10330514e-02, 4.03311859e-03, -9.30951174e-04, 1.44419168e-04, -1.54895202e-05, 1.15425912e-06, -5.87356683e-08, 1.94729036e-09, -3.7906008e-11, 3.28589831e-13),
    16: (-3.61123, -5.78322357e-02, 1.73823444e-02, -2.38775454e-03, -4.21593264e-04, 2.60245745e-04, -5.59939196e-05, 7.02242059e-06, -5.61660546e-07, 2.90183639e-08, -9.37886464e-10, 1.72431592e-11, -1.37596519e-13, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12044829B2/embodiment-4")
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
