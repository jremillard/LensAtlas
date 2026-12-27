"""US11314050B2/embodiment-7: miniature camera lens, 8 elements, 5.67 mm, f/1.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.67 / 1.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.533, None),  # 1: stop
    (3.415, 0.888, (1.545, 56.1)),
    (18.869, 0.035, None),
    (3.701, 0.31, (1.669, 19.5)),
    (2.819, 0.386, None),  # 5
    (5.625, 0.324, (1.669, 19.5)),
    (5.334, 0.048, None),
    (INF, 0.195, None),
    (8.799, 0.34, (1.669, 19.5)),
    (8.7, 0.09, None),  # 10
    (57.035, 1.144, (1.544, 56)),
    (-4.646, 0.198, None),
    (-1.695, 0.39, (1.669, 19.5)),
    (-2.166, 0.035, None),
    (1.985, 0.556, (1.544, 56)),  # 15
    (2.587, 1.016, None),
    (3.616, 0.51, (1.545, 56.1)),
    (2.018, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.578, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.7504, 4.9695e-03, 1.834e-03, -1.8037e-03, 8.7042e-04, -2.3479e-04, 3.1579e-05, -1.936e-06, 0.0, 0.0),
    3: (0.0, -1.6207e-02, 7.8154e-03, -3.6175e-03, 1.4743e-03, -4.2717e-04, 6.519e-05, -3.7468e-06, 0.0, 0.0),
    4: (-1.0965, -2.8445e-02, 2.0141e-03, -1.6842e-03, 2.2951e-03, -9.7879e-04, 1.7159e-04, -8.3518e-06, 0.0, 0.0),
    5: (0.13351, -2.2187e-02, -9.6625e-03, 4.3351e-03, -1.5205e-03, 4.5373e-04, -1.4707e-04, 2.3364e-05, 0.0, 0.0),
    6: (-0.33437, -2.3183e-02, 5.8441e-03, -7.3937e-03, 2.5521e-03, -6.4085e-04, 9.8782e-05, -4.8487e-06, 0.0, 0.0),
    7: (-1.9277, -3.5738e-02, 9.5618e-03, -7.3112e-03, 2.0227e-03, 2.3595e-04, -1.802e-04, 1.6476e-05, 0.0, 0.0),
    9: (0.0, -3.5647e-02, 2.0027e-03, -4.3317e-03, 9.4333e-04, 2.1208e-03, -1.3869e-03, 3.1895e-04, -2.8389e-05, 0.0),
    10: (0.64462, -2.9396e-02, 1.9626e-02, -2.7609e-02, 1.9168e-02, -6.8961e-03, 1.2421e-03, -8.7541e-05, -3.9294e-07, 0.0),
    11: (0.0, -2.0362e-02, 2.7805e-02, -3.0796e-02, 1.6077e-02, -2.7614e-03, -1.1717e-03, 6.8926e-04, -1.2876e-04, 8.5004e-06),
    12: (-0.11099, -3.8398e-02, 1.4928e-02, -2.5175e-03, -4.7988e-03, 4.2828e-03, -1.6293e-03, 3.2872e-04, -3.4638e-05, 1.5362e-06),
    13: (-1.0, 7.028e-02, -5.4183e-02, 3.7564e-02, -2.0107e-02, 7.9536e-03, -2.0365e-03, 3.0698e-04, -2.4027e-05, 6.9831e-07),
    14: (-1.0, 3.2205e-02, -2.6309e-02, 1.8723e-02, -8.4381e-03, 2.648e-03, -5.5793e-04, 7.673e-05, -6.3825e-06, 2.4385e-07),
    15: (-1.0, -4.6607e-02, 1.3183e-02, -6.8213e-03, 2.1927e-03, -4.8423e-04, 7.4023e-05, -7.5083e-06, 4.536e-07, -1.2119e-08),
    16: (-1.0, 2.3749e-03, -8.8938e-03, 1.592e-03, -9.2175e-05, -9.2374e-06, 1.8687e-06, -1.1342e-07, 1.9103e-09, 3.4886e-11),
    17: (-1.0, -9.2672e-02, 2.1419e-02, -3.8325e-03, 6.4837e-04, -9.2158e-05, 9.2698e-06, -5.9028e-07, 2.1104e-08, -3.2117e-10),
    18: (-1.0, -1.0166e-01, 2.8558e-02, -6.7977e-03, 1.2148e-03, -1.5413e-04, 1.31e-05, -6.9446e-07, 2.0531e-08, -2.5726e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11314050B2/embodiment-7")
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
