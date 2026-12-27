"""US12044829B2/embodiment-9: wide-angle lens, 7 elements, 4.83 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.83 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.4422, 0.304, (1.686, 18.4)),  # 1
    (-6.7907, 0.407, None),
    (INF, -0.387, None),  # 3: stop
    (2.1341, 0.659, (1.545, 56.1)),
    (3.702, 0.486, None),  # 5
    (27.9259, 0.302, (1.582, 30.2)),
    (-250.0, -0.098, None),
    (INF, 0.192, None),
    (-250.0, 0.781, (1.544, 56)),
    (-3.1522, 0.394, None),  # 10
    (-2.6531, 0.437, (1.686, 18.4)),
    (-5.1372, 0.403, None),
    (6.6688, 0.853, (1.544, 56)),
    (-6.9988, 0.465, None),
    (4.392, 0.609, (1.544, 56)),  # 15
    (1.4357, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (-52.9836, 3.02255419e-02, -8.68979027e-03, 6.51857001e-03, -2.86163168e-03, 6.65687821e-04, -6.03735182e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-43.1492, 5.01078382e-02, -2.92897704e-02, 2.82842356e-02, -1.51608333e-02, 4.27372893e-03, -4.64873369e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.396222, -1.51287772e-02, 7.1232213e-03, -3.1187508e-03, 7.59260911e-03, -6.40341555e-03, 2.22717163e-03, -2.0040194e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.69767971e-02, 1.59749364e-02, -1.27439781e-02, 9.89478768e-03, -4.56631621e-03, 8.6798006e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -4.18269645e-02, -2.84965071e-02, 4.06121965e-02, -6.45019792e-02, 4.92249924e-02, -1.81782036e-02, 2.20719994e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -5.25437978e-02, -2.19316613e-02, 4.77916851e-03, 3.34517261e-03, 6.65409198e-04, -1.18266207e-03, 2.39651599e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.70358741e-02, 5.11937462e-03, -4.34548591e-02, 5.72777156e-02, -3.38357899e-02, 1.01429511e-02, -1.208556e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -4.20897512e-02, -1.41077932e-02, 2.96926827e-02, -2.95446178e-02, 1.62380387e-02, -4.86415078e-03, 6.2287619e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -8.75131327e-02, 4.73488355e-02, -1.94231592e-02, 2.99024677e-02, -2.49733955e-02, 1.01681289e-02, -2.01547894e-03, 1.52675187e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -5.82225497e-02, 1.42023078e-02, 6.96870686e-04, 9.55070166e-03, -9.09243426e-03, 3.57242794e-03, -7.10257349e-04, 6.79701664e-05, -2.30286823e-06, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 4.71362985e-02, -4.50360067e-02, 7.08558946e-03, 1.25418006e-02, -1.30766039e-02, 6.73112328e-03, -2.16314214e-03, 4.53315634e-04, -6.17300528e-05, 5.26158544e-06, -2.55035604e-07, 5.36689595e-09, 0.0),
    14: (0.0, 1.25760341e-01, -5.04148686e-02, 5.32661394e-03, 3.32220064e-03, -1.78729707e-03, 4.55900216e-04, -7.37999421e-05, 8.05922647e-06, -5.94305253e-07, 2.84120487e-08, -7.94401516e-10, 9.83989428e-12, 0.0),
    15: (0.0, -6.27175279e-02, -1.20563828e-03, 1.59449717e-02, -1.12224727e-02, 4.32286645e-03, -1.04951489e-03, 1.70117321e-04, -1.89199503e-05, 1.45156282e-06, -7.55822108e-08, 2.55133095e-09, -5.03675967e-11, 4.41431021e-13),
    16: (-3.78846, -5.49547681e-02, 1.91848164e-02, -4.57706086e-03, 5.98937446e-04, -1.36574033e-05, -9.03558145e-06, 1.66837161e-06, -1.51453382e-07, 8.18037178e-09, -2.65978972e-10, 4.81303985e-12, -3.72778527e-14, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12044829B2/embodiment-9")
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
