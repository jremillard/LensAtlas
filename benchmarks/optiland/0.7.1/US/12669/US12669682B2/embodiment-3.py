"""US12669682B2/embodiment-3: camera lens, 6 elements, 11.84 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10000.0
STOP = 1
EPD = 11.84 / 1.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.501, None),  # 1: stop
    (3.7346, 2.037, (1.545, 56.1)),
    (47.098, 0.035, None),
    (5.4174, 0.42, (1.639, 23.5)),
    (2.6404, 0.628, None),  # 5
    (6.2266, 0.658, (1.544, 56)),
    (8.2727, 0.302, None),
    (INF, 0.329, None),
    (12.8469, 0.624, (1.669, 19.5)),
    (25.9033, -0.337, None),  # 10
    (INF, 1.359, None),
    (-1.4486, 0.44, (1.587, 28.3)),
    (-1.8647, 0.035, None),
    (3.6344, 0.84, (1.544, 56)),
    (5.3213, 4.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.715, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.285707, 5.83758047e-04, 5.49905667e-05, -4.53178746e-05, 2.72079266e-05, -9.35660708e-06, 1.99363143e-06, -2.67543534e-07, 2.19318817e-08, -1.00935672e-09, 1.97703368e-11, 0.0, 0.0),
    3: (0.0, 1.39618618e-03, 2.43261225e-03, -3.67534963e-03, 2.70887722e-03, -1.27149699e-03, 4.05270239e-04, -8.98963108e-05, 1.38864324e-05, -1.46411625e-06, 1.00411534e-07, -4.03598267e-09, 7.21252703e-11),
    4: (0.0, -2.06314149e-02, 8.27249581e-03, -6.5677944e-03, 4.69714334e-03, -2.37633708e-03, 8.41827485e-04, -2.10414225e-04, 3.68834723e-05, -4.42871867e-06, 3.46485525e-07, -1.58965607e-08, 3.24181172e-10),
    5: (0.0, -2.96482708e-02, 6.28792344e-03, -3.82176043e-03, 2.75662931e-03, -1.68477885e-03, 7.43294695e-04, -2.27413668e-04, 4.66342981e-05, -6.09707321e-06, 4.58757657e-07, -1.51067032e-08, 0.0),
    6: (0.0, -7.1817431e-03, 1.66082696e-03, -3.09451713e-03, 2.89884936e-03, -1.87954914e-03, 8.28900879e-04, -2.45000262e-04, 4.78358193e-05, -5.92303583e-06, 4.21500621e-07, -1.31080826e-08, 0.0),
    7: (-10.7015, -1.05147493e-02, 2.66541685e-03, -2.48899447e-03, 1.87378363e-03, -1.08709419e-03, 4.33518304e-04, -1.12499248e-04, 1.8178478e-05, -1.66573268e-06, 6.63270843e-08, 0.0, 0.0),
    9: (0.0, -2.00952132e-02, 2.42541887e-03, -1.32766057e-03, 8.64508192e-04, -4.62508826e-04, 1.48491067e-04, -2.81417925e-05, 2.84915101e-06, -1.14928967e-07, 0.0, 0.0, 0.0),
    10: (0.0, -1.92756245e-02, 1.85246584e-04, 1.82689178e-03, -2.38096407e-03, 1.78075185e-03, -8.85280548e-04, 2.90574272e-04, -6.22424472e-05, 8.3982801e-06, -6.48814094e-07, 2.18653183e-08, 0.0),
    12: (-1.0, 9.08050026e-02, -9.7568407e-02, 9.00761032e-02, -6.44455034e-02, 3.44786986e-02, -1.33201826e-02, 3.60029281e-03, -6.52115856e-04, 7.2894097e-05, -4.03677439e-06, 3.55317611e-09, 7.40999005e-09),
    13: (-1.0, 3.2126936e-02, -2.63389375e-02, 2.45528214e-02, -1.71083409e-02, 8.94899664e-03, -3.41085435e-03, 9.32941407e-04, -1.80094783e-04, 2.38542943e-05, -2.05892482e-06, 1.04221016e-07, -2.34642744e-09),
    14: (0.0, -7.05120915e-02, 3.47532504e-02, -1.83586109e-02, 7.6926161e-03, -2.43443845e-03, 5.6808112e-04, -9.61572778e-05, 1.15791798e-05, -9.61361952e-07, 5.20381742e-08, -1.64389086e-09, 2.28461502e-11),
    15: (0.0, -3.87707486e-02, 1.26667456e-02, -5.14816654e-03, 1.73747831e-03, -4.45099079e-04, 8.28868294e-05, -1.0936991e-05, 9.94560358e-07, -5.96839863e-08, 2.18733367e-09, -4.18784815e-11, 2.7992784e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12669682B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
