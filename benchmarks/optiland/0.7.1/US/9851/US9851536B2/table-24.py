"""US9851536B2/table-24: miniature camera lens, 7 elements, 5.564 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.564 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.835295814, 0.9, (1.583, 30.2)),  # 1
    (9.202478641, 0.285, None),
    (INF, 0.0, None),  # 3: stop
    (3.441455186, 0.3, (1.65, 21.4)),
    (3.071668034, 0.224, None),  # 5
    (23.31186563, 0.956, (1.565, 58)),
    (-6.477580922, 0.444, None),
    (-17.052696, 0.683, (1.583, 30.2)),
    (-9.094338954, 0.484, None),
    (-1.774149519, 1.31, (1.65, 21.4)),  # 10
    (-2.201644982, 0.05, None),
    (4.867708036, 1.71, (1.565, 58)),
    (-2.705046837, 0.05, None),
    (-494.7308627, 0.319, (1.632, 23.4)),
    (1.888118555, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.844, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.768284, -1.475794e-03, -2.331608e-04, -4.121856e-05, 1.938112e-05, -4.307645e-06, -1.796938e-07, 5.534772e-08),
    2: (-51.0, -1.088211e-03, 2.06278e-03, -8.257885e-04, 2.459819e-04, -3.183023e-05, -2.247683e-06, 9.836096e-07),
    4: (-11.35316, -5.308306e-03, -1.187216e-02, 3.585864e-03, -4.42145e-04, -8.389137e-07, 2.054647e-06, -1.37278e-07),
    5: (-1.08272938, -2.364538e-02, -5.094192e-03, 2.778677e-03, -6.203167e-04, 8.042273e-05, -9.987278e-06, -1.23346e-07),
    6: (35.0186, 4.629937e-03, 2.194458e-04, 5.904392e-04, -3.772064e-04, 8.304326e-05, -1.015623e-05, -1.487042e-07),
    7: (6.814113, -9.146872e-03, -1.315089e-03, 1.721749e-03, -6.934823e-04, 1.46154e-04, -1.37492e-05, 5.950855e-07),
    8: (44.24743, -2.590179e-02, -1.117375e-03, 1.799055e-04, 1.170661e-05, -8.184639e-06, 2.951361e-06, -1.618381e-06),
    9: (-2.0245, -1.978975e-02, -1.703764e-03, -1.278484e-05, -2.950492e-05, 1.81852e-05, -1.04202e-06, -3.109811e-07),
    10: (-1.5565418, 2.414207e-02, -6.364618e-03, 1.33973e-03, -6.883022e-05, 1.340413e-05, -1.827701e-06, 8.816615e-08),
    11: (-1.6036603, 1.317775e-02, -2.350597e-03, 5.62775e-04, -5.960294e-05, 5.877376e-06, -3.791703e-07, 1.052032e-08),
    12: (-0.95913015, -1.104408e-02, 1.594649e-03, -1.783258e-04, 9.891271e-06, -3.399782e-07, 8.475571e-09, -1.363672e-10),
    13: (-21.98867, -5.90283e-03, 2.891567e-03, -3.862756e-04, 2.474392e-05, -8.467402e-07, 1.489296e-08, -1.069406e-10),
    14: (49.0, -8.544737e-03, 1.563878e-03, -1.634816e-04, 9.876828e-06, -3.371806e-07, 5.979359e-09, -4.271087e-11),
    15: (-7.302732, -5.130267e-03, 4.397092e-04, -2.936151e-05, 1.303617e-06, -3.620071e-08, 5.537102e-10, -3.571421e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9851536B2/table-24")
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
