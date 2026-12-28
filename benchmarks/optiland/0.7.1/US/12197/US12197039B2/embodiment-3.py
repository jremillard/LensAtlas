"""US12197039B2/embodiment-3: miniature camera lens, 8 elements, 7.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.4 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.7427, None),  # 1: stop
    (2.8274, 0.8296, (1.547, 56.1)),
    (7.8193, 0.03, None),
    (6.3216, 0.23, (1.68, 20.4)),
    (4.2592, 0.2656, None),  # 5
    (7.8382, 0.4916, (1.547, 56.1)),
    (13.2115, 0.426, None),
    (-22.2791, 0.4558, (1.571, 37.3)),
    (-9.1842, 0.1028, None),
    (-29.3418, 0.23, (1.68, 20.4)),  # 10
    (33.1308, 0.544, None),
    (66.5267, 0.5255, (1.571, 37.3)),
    (-19.2124, 0.9931, None),
    (7.4956, 0.949, (1.547, 56.1)),
    (63.6269, 1.2004, None),  # 15
    (-3.7208, 0.4338, (1.537, 55.7)),
    (12.1418, 0.2172, None),
    (INF, 0.555, (1.517, 64.2)),
    (INF, 0.2876, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.8135e-04, 1.4695e-03, -9.8024e-04, 2.965e-04, -3.7282e-05, -1.8101e-06, 4.8916e-07, -4.6685e-08, 0.0),
    3: (0.0, 5.8799e-03, -1.1229e-02, 6.9234e-03, -1.8814e-03, 2.1213e-04, -5.764e-06, 0.0, 0.0, 0.0),
    4: (0.0, 6.7215e-03, -9.9798e-03, 5.3581e-03, -3.695e-04, -3.9883e-04, 1.069e-04, -7.3991e-06, 0.0, 0.0),
    5: (0.0, 5.9026e-03, -1.7047e-03, 3.5607e-04, 1.25e-03, -7.3332e-04, 1.7565e-04, -1.7135e-05, 0.0, 0.0),
    6: (14.1209, -3.0602e-03, -1.3533e-03, 2.6599e-03, -3.313e-03, 2.7041e-03, -1.2672e-03, 3.4897e-04, -5.0744e-05, 2.8863e-06),
    7: (-7.5982, -2.3171e-05, -3.4904e-03, 5.2231e-03, -4.6374e-03, 2.6429e-03, -9.2517e-04, 2.1565e-04, -3.3651e-05, 3.0325e-06),
    8: (0.0, -8.3204e-03, -7.2517e-03, 4.8659e-03, -6.2078e-03, 4.7671e-03, -2.3434e-03, 7.0461e-04, -1.1858e-04, 8.5167e-06),
    9: (0.0, 2.8649e-03, -2.2987e-02, 2.4692e-02, -2.4624e-02, 1.6727e-02, -7.2924e-03, 1.9486e-03, -2.9044e-04, 1.8501e-05),
    10: (0.0, -1.2403e-02, -1.1957e-02, 1.089e-02, -6.3979e-03, 2.931e-03, -9.6631e-04, 2.0544e-04, -2.4896e-05, 1.2939e-06),
    11: (0.0, -2.0719e-02, 1.4201e-04, 7.1625e-04, 2.6685e-04, -2.8838e-04, 9.1964e-05, -1.4989e-05, 1.2818e-06, -4.6354e-08),
    12: (0.0, -5.7024e-03, -5.0508e-03, 3.8933e-03, -1.9767e-03, 6.0763e-04, -1.1768e-04, 1.4169e-05, -9.7486e-07, 2.9543e-08),
    13: (0.0, -7.9212e-03, -2.01e-03, 1.587e-03, -5.6352e-04, 1.0558e-04, -1.0217e-05, 4.3474e-07, -8.0566e-10, -3.351e-10),
    14: (-0.6486, -7.377e-03, -1.3039e-03, 2.0998e-04, -1.9182e-05, 4.3804e-07, 7.4692e-08, -6.3634e-09, 1.9634e-10, -2.2313e-12),
    15: (0.0, 3.9986e-03, -2.6172e-03, 3.3795e-04, -2.4378e-05, 9.3362e-07, 2.2885e-09, -1.9395e-09, 7.5181e-11, -9.4606e-13),
    16: (-1.3454, 1.2619e-03, -1.6696e-03, 3.4211e-04, -3.0269e-05, 1.5164e-06, -4.6391e-08, 8.6372e-10, -9.0314e-12, 4.0791e-14),
    17: (0.0, -5.814e-03, 5.7975e-05, 4.822e-05, -5.6746e-06, 3.1874e-07, -1.0472e-08, 2.0504e-10, -2.2066e-12, 9.994e-15),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12197039B2/embodiment-3")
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
