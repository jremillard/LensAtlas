"""US11686922B2/embodiment-1: wide-angle lens, 7 elements, 3.9 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.9 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (-32.21, 0.608, (1.556, 45.8)),  # 1
    (23.948, 0.03, None),
    (1.6, 0.308, (1.595, 30.3)),
    (1.728, 0.394, None),
    (INF, 0.1, None),  # 5: stop
    (11.592, 0.871, (1.544, 56)),
    (-2.484, -0.171, None),
    (INF, 0.724, None),
    (-2.965, 0.343, (1.66, 20.4)),
    (-9.404, 0.199, None),  # 10
    (-2.908, 1.094, (1.544, 56)),
    (-0.901, 0.032, None),
    (3.024, 0.595, (1.559, 40.4)),
    (0.873, 0.45, None),
    (18.418, 0.569, (1.583, 30.2)),  # 15
    (22.815, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-53.951, 6.9994e-02, -3.2349e-02, 1.4563e-02, -4.6199e-03, 9.6574e-04, -1.1701e-04, 6.0098e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-49.692, 7.0286e-02, -7.5009e-02, 5.9054e-02, -3.2838e-02, 1.2233e-02, -2.8858e-03, 3.8756e-04, -2.2446e-05, 0.0, 0.0, 0.0),
    3: (-4.3353, 4.404e-02, -7.5594e-02, -3.3951e-02, 7.2065e-02, -3.1211e-02, 4.465e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.9773, -3.0456e-02, 8.275e-02, -2.8525e-01, 4.4265e-01, -3.2181e-01, 1.0971e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (30.291, -1.7045e-02, 6.7735e-03, -5.9295e-02, 8.8206e-02, -9.0523e-02, 3.6675e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.5985, -3.9956e-02, -3.7368e-02, 8.9862e-02, -1.5419e-01, 1.4209e-01, -7.0113e-02, 1.3611e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.3119e-01, -8.5361e-02, 1.8836e-01, -2.2163e-01, 1.9898e-01, -1.0762e-01, 3.1217e-02, -3.7791e-03, 0.0, 0.0, 0.0),
    10: (0.0, -3.1414e-02, -1.4031e-01, 1.8292e-01, -1.0764e-01, 2.7607e-02, 3.1943e-03, -3.9794e-03, 9.6893e-04, -8.252e-05, 0.0, 0.0),
    11: (-0.65663, 9.8083e-02, -1.8982e-01, 1.5405e-01, -3.3586e-02, -2.9407e-02, 2.4773e-02, -8.1223e-03, 1.2922e-03, -8.2133e-05, 0.0, 0.0),
    12: (-3.9842, -1.6755e-01, 1.6079e-01, -1.4407e-01, 9.314e-02, -3.7216e-02, 9.2101e-03, -1.3937e-03, 1.1868e-04, -4.3545e-06, 0.0, 0.0),
    13: (-5.3024, -9.896e-02, 4.9794e-02, -1.6453e-02, 3.6715e-03, -5.5558e-04, 5.5845e-05, -3.5577e-06, 1.2986e-07, -2.0673e-09, 0.0, 0.0),
    14: (-4.9875, -3.4571e-02, 2.1625e-02, -1.0693e-02, 3.5906e-03, -8.2719e-04, 1.325e-04, -1.4732e-05, 1.1082e-06, -5.3408e-08, 1.4798e-09, -1.7856e-11),
    15: (-89.976, 5.4239e-02, -2.4608e-02, 5.4153e-03, -7.0721e-04, 6.2611e-05, -5.0144e-06, 4.2812e-07, -2.9749e-08, 1.3028e-09, -3.0834e-11, 2.9989e-13),
    16: (4.5475, 4.3884e-02, -2.4312e-02, 6.8262e-03, -1.2376e-03, 1.5331e-04, -1.3113e-05, 7.6832e-07, -3.011e-08, 7.509e-10, -1.0725e-11, 6.6463e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11686922B2/embodiment-1")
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
