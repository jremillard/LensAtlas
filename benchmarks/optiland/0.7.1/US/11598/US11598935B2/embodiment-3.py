"""US11598935B2/embodiment-3: wide-angle lens, 9 elements, 4.51 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.51 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.918, 0.372, (1.559, 40.4)),  # 1
    (-3.989, 0.03, None),
    (1.926, 0.541, (1.559, 40.4)),
    (2.48, 0.209, None),
    (INF, 0.159, None),  # 5: stop
    (12.024, 0.25, (1.607, 26.6)),
    (10.411, 0.107, None),
    (-133.041, 0.758, (1.544, 55.9)),
    (-2.61, -0.38, None),
    (INF, 0.426, None),  # 10
    (-115.01, 0.25, (1.686, 18.4)),
    (-7.932, 0.05, None),
    (-9.109, 0.25, (1.686, 18.4)),
    (8.922, 0.779, None),
    (-3.347, 0.378, (1.686, 18.4)),  # 15
    (-4.904, 0.089, None),
    (-3.944, 0.945, (1.544, 55.9)),
    (-1.015, 0.035, None),
    (5.866, 0.631, (1.559, 40.4)),
    (1.012, 1.0, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.236, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-34.16, 2.6519e-02, 2.3154e-03, -1.4625e-03, 1.0598e-03, -6.7508e-04, 3.161e-04, -8.9981e-05, 1.4028e-05, -9.1814e-07),
    2: (-14.628, 6.0867e-02, -9.5477e-03, -3.3541e-03, 1.5415e-02, -1.7076e-02, 1.0941e-02, -4.1804e-03, 8.8626e-04, -8.0211e-05),
    3: (0.37313, -6.117e-02, 5.1251e-02, -5.2262e-02, 3.1147e-02, -1.0532e-02, 1.0095e-03, 0.0, 0.0, 0.0),
    4: (-10.612, -6.1102e-03, 2.6836e-02, -7.7331e-02, 1.6378e-01, -2.6716e-01, 2.8881e-01, -1.9541e-01, 7.3997e-02, -1.1834e-02),
    6: (0.0, -2.9223e-02, 1.9159e-02, -4.7841e-02, 3.0386e-02, -1.3646e-02, 3.6976e-03, 0.0, 0.0, 0.0),
    7: (0.0, 3.4385e-03, 3.8596e-02, -5.0569e-02, 1.368e-02, 1.6483e-03, -4.5975e-04, 0.0, 0.0, 0.0),
    8: (0.0, 9.0259e-03, 3.0985e-02, -2.3762e-02, -3.019e-03, 4.5809e-03, -1.3638e-03, 0.0, 0.0, 0.0),
    9: (-11.818, -2.0288e-01, 2.4414e-01, -2.509e-01, 1.6797e-01, -7.4853e-02, 2.0391e-02, -2.7608e-03, 0.0, 0.0),
    11: (-90.0, -7.0586e-02, -5.9524e-03, 4.3053e-02, -5.0571e-02, 1.086e-02, 5.8534e-03, -1.9915e-03, 0.0, 0.0),
    12: (9.8245, 1.9084e-01, -4.9598e-01, 5.4784e-01, -3.6484e-01, 1.4921e-01, -3.3493e-02, 3.0961e-03, 0.0, 0.0),
    13: (12.586, 1.0965e-01, -3.2827e-01, 3.0192e-01, -1.3369e-01, 3.2353e-02, -4.1243e-03, 2.1723e-04, 0.0, 0.0),
    14: (20.269, -6.4403e-02, 1.1947e-02, -2.0424e-02, 4.1309e-02, -3.9984e-02, 2.1341e-02, -6.628e-03, 1.1349e-03, -8.23e-05),
    15: (-2.3963, -4.4804e-02, 3.8559e-03, -1.0834e-02, 1.342e-02, -8.0388e-03, 2.458e-03, -3.6911e-04, 2.3703e-05, 0.0),
    16: (0.0, -1.2243e-01, 1.4055e-01, -1.2476e-01, 6.6755e-02, -2.1594e-02, 3.9611e-03, -2.936e-04, -1.35e-05, 2.4178e-06),
    17: (0.40995, -1.6329e-01, 2.2628e-01, -1.8494e-01, 9.4834e-02, -3.0782e-02, 6.332e-03, -7.993e-04, 5.6447e-05, -1.7073e-06),
    18: (-4.0051, -1.101e-01, 7.9588e-02, -4.3176e-02, 1.7737e-02, -4.8232e-03, 8.3969e-04, -9.0726e-05, 5.5564e-06, -1.4731e-07),
    19: (-2.2206, -5.544e-02, 1.3948e-02, -2.6326e-03, 3.2398e-04, -2.2084e-05, 5.919e-07, 1.5165e-08, -1.3218e-09, 2.3156e-11),
    20: (-4.9265, -3.0385e-02, 8.4776e-03, -1.7835e-03, 2.6148e-04, -2.6467e-05, 1.7809e-06, -7.5384e-08, 1.8089e-09, -1.8678e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-3")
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
