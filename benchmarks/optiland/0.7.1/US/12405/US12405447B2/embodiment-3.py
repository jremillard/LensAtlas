"""US12405447B2/embodiment-3: wide-angle lens, 7 elements, 2.49 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.49 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (-82.4748, 0.926, (1.583, 59.5)),  # 1
    (3.5729, 2.832, None),
    (-3.9119, 0.672, (1.543, 53.1)),
    (-10.0828, 1.924, None),
    (INF, 0.161, None),  # 5: stop
    (-27102.5833, 0.665, (1.607, 56.7)),
    (-4.6002, 0.48, None),
    (14.805, 1.218, (1.534, 55.9)),
    (-6.8095, 0.01, None),
    (INF, 0.327, None),  # 10
    (5.7964, 1.905, (1.706, 53.3)),
    (-5.4729, 0.134, None),
    (-4.5098, 0.615, (1.946, 17.9)),
    (10.4681, 0.378, None),
    (9.8576, 0.523, (1.614, 26)),  # 15
    (306.5509, 1.5, None),
    (INF, 0.7, (1.516, 64.1)),
    (INF, 0.685, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-81.8622, 3.1533231e-04, 1.3152755e-04, -2.0704027e-05, 1.6035154e-06, -7.3137056e-08, 2.0046755e-09, -2.8988515e-11, 3.7617621e-14, 5.9382589e-15, -9.0812851e-17, 4.5528198e-19),
    2: (-0.0749126, -1.767898e-03, 3.5263063e-04, -1.7672371e-04, 7.1303477e-05, -1.7686141e-05, 2.3161401e-06, -1.5236695e-07, 4.0479858e-09, 0.0, 0.0, 0.0),
    3: (-0.297445, 2.1426683e-02, -9.9885396e-04, -1.1121974e-03, 4.3717756e-04, -7.9990259e-05, 7.6623614e-06, -3.0509549e-07, 0.0, 0.0, 0.0, 0.0),
    4: (-18.0964, 2.9823008e-02, 1.2705198e-04, -5.992716e-04, -1.9531011e-04, 3.028495e-04, -9.6008198e-05, 1.0784358e-05, 0.0, 0.0, 0.0, 0.0),
    6: (23.3371, 4.5552423e-03, 2.9178449e-03, -1.7309222e-02, 2.8322313e-02, -2.8822652e-02, 1.8121713e-02, -6.7912309e-03, 1.3850806e-03, -1.1775772e-04, 0.0, 0.0),
    7: (-0.706868, 1.336897e-02, -7.7985174e-03, 1.1232616e-03, -1.9275642e-04, 7.8110101e-05, -1.1212165e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-28.4365, 1.7171001e-02, -7.0817986e-03, 7.9079115e-04, 7.9369563e-04, -5.5234691e-04, 1.8644754e-04, -3.1985932e-05, 2.2080907e-06, 0.0, 0.0, 0.0),
    9: (7.211, 5.6669557e-03, -1.6060004e-03, 1.1446212e-03, -7.5406857e-04, 3.3774848e-04, -8.4426136e-05, 1.1726856e-05, -6.6754701e-07, 0.0, 0.0, 0.0),
    15: (15.2522, -2.4679024e-03, -7.2417203e-03, 4.1257674e-03, -3.1596032e-03, 1.4949962e-03, -4.4432447e-04, 8.6184847e-05, -9.7591162e-06, 4.7326373e-07, 0.0, 0.0),
    16: (-31.5891, 1.0934948e-02, -7.6591415e-03, 4.6347872e-03, -3.2213098e-03, 1.3891758e-03, -3.6266633e-04, 5.8462936e-05, -5.3554682e-06, 2.1107756e-07, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12405447B2/embodiment-3")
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
