"""US11774728B2/embodiment-2: wide-angle lens, 7 elements, 3.7 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.7 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.8411, 0.411, (1.642, 22.5)),  # 1
    (-5.2031, 0.638, None),
    (INF, -0.316, None),  # 3: stop
    (2.8586, 0.348, (1.566, 37.4)),
    (2.5813, 0.078, None),  # 5
    (1.9678, 0.239, (1.686, 18.4)),
    (2.4908, 0.243, None),
    (INF, -0.029, None),
    (7.7942, 0.73, (1.544, 56)),
    (-3.7828, 0.183, None),  # 10
    (-13.2484, 0.23, (1.686, 18.4)),
    (11.1975, 0.546, None),
    (-4.0008, 0.858, (1.544, 56)),
    (-1.1517, 0.329, None),
    (3.4357, 0.52, (1.544, 56)),  # 15
    (1.0356, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (0.0, 9.83795561e-02, -3.19720421e-02, 1.24812888e-02, -4.71950071e-03, 1.43692201e-03, -2.64878619e-04, 1.98486648e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (2.58643, 1.78708496e-01, -9.72956805e-02, 9.02187508e-02, -6.80109371e-02, 3.43267978e-02, -9.21179626e-03, 9.43551493e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.63685, 9.85181755e-02, -1.1620304e-01, 1.36046887e-01, -1.03403418e-01, 5.22458775e-02, -1.13730272e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.81535271e-02, -2.32496512e-02, 9.21108405e-02, -6.69140358e-02, 2.65345891e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -5.47789458e-02, 7.67027619e-03, -7.92146713e-02, 1.77519354e-01, -1.88052844e-01, 9.65840564e-02, -1.99174216e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 2.61902575e-03, -2.19087256e-02, -1.61005936e-02, 3.02686017e-02, -1.47652972e-02, -2.63259761e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.69014678e-02, -1.77950684e-02, 4.30478519e-02, -6.68006186e-02, 5.34009589e-02, -1.75379242e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -9.25290593e-02, 4.63755594e-02, -2.63158748e-02, -2.46301029e-02, 3.82104579e-02, -1.81123811e-02, 2.81642822e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-90.0, -2.71126475e-01, 9.47863763e-02, 3.30975057e-02, -1.48512987e-01, 1.21234994e-01, -3.7036954e-02, 3.86161566e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-81.6319, -1.66779054e-01, 7.20823757e-02, 5.01380771e-02, -1.38375845e-01, 1.32060221e-01, -7.26099345e-02, 2.46545661e-02, -4.74288267e-03, 3.97143293e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 8.89885895e-03, -4.47178514e-02, 3.87081448e-02, -1.09230499e-02, -1.71582639e-03, 1.71831244e-03, -3.56179874e-04, 2.39941004e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-1.10695, 1.00914218e-01, -1.37381574e-01, 1.18343717e-01, -6.55469539e-02, 1.93510663e-02, 9.97660245e-04, -2.81229131e-03, 9.4899602e-04, -1.53832029e-04, 1.26170158e-05, -4.20109989e-07, 0.0, 0.0, 0.0),
    15: (0.0, -1.05718686e-01, -4.83977719e-02, 1.10694568e-01, -9.16425677e-02, 4.76968377e-02, -1.73811762e-02, 4.61646593e-03, -9.07718313e-04, 1.32211595e-04, -1.4079337e-05, 1.06409985e-06, -5.39742688e-08, 1.64494146e-09, -2.27334353e-11),
    16: (-1.01315, -3.36025956e-01, 2.27695713e-01, -1.30826124e-01, 5.87371628e-02, -1.996947e-02, 5.07901564e-03, -9.62656295e-04, 1.35527666e-04, -1.40678415e-05, 1.05990647e-06, -5.62764431e-08, 1.99391509e-09, -4.22697961e-11, 4.0516173e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774728B2/embodiment-2")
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
