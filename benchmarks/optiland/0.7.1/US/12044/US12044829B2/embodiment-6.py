"""US12044829B2/embodiment-6: wide-angle lens, 7 elements, 4.91 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.91 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.6299, 0.392, (1.639, 23.5)),  # 1
    (-10.7301, 0.421, None),
    (INF, -0.391, None),  # 3: stop
    (2.1693, 0.662, (1.545, 56.1)),
    (3.3796, 0.424, None),  # 5
    (7.2039, 0.296, (1.686, 18.4)),
    (5.8662, -0.023, None),
    (INF, 0.096, None),
    (11.7463, 0.81, (1.544, 56)),
    (-3.2545, 0.51, None),  # 10
    (-2.5278, 0.371, (1.686, 18.4)),
    (-4.232, 0.381, None),
    (6.5131, 0.854, (1.544, 56)),
    (-6.9852, 0.401, None),
    (4.3771, 0.601, (1.544, 56)),  # 15
    (1.4676, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.449, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (-99.0, 2.81366229e-02, -3.88057717e-03, 2.92368145e-03, -1.34976351e-03, 3.31308056e-04, -3.18788745e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-71.3596, 5.18612949e-02, -2.13614285e-02, 2.31625513e-02, -1.37336472e-02, 4.35378678e-03, -5.41484884e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.392015, -6.87546884e-03, -1.67857099e-02, 4.2844621e-02, -4.18744589e-02, 2.27110534e-02, -6.54371151e-03, 8.11833502e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -4.02333882e-02, 3.0499279e-02, -3.25071972e-02, 2.64467697e-02, -1.19396988e-02, 2.2509888e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -5.91081499e-02, 3.13757601e-02, -6.18627417e-02, 6.1508075e-02, -3.82314963e-02, 1.2757983e-02, -2.01523889e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -8.42979591e-02, 6.83749472e-02, -1.20733547e-01, 1.26087437e-01, -7.39002421e-02, 2.25422896e-02, -2.83291495e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -6.06653671e-02, 6.62435974e-02, -1.24818543e-01, 1.35215059e-01, -8.02653938e-02, 2.44896915e-02, -2.95865625e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -3.24167423e-02, -2.37589381e-02, 4.64421526e-02, -4.55908328e-02, 2.5013969e-02, -7.52816026e-03, 9.83740735e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -8.5450114e-02, 3.60180459e-02, -6.00961841e-03, 2.44889637e-02, -2.62022347e-02, 1.19406112e-02, -2.54771235e-03, 2.04402608e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -4.86827414e-02, -3.59158041e-02, 7.43860433e-02, -5.01265733e-02, 2.17218299e-02, -6.80387791e-03, 1.51882457e-03, -2.11268936e-04, 1.32076673e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 6.62221915e-02, -8.91027111e-02, 4.86897674e-02, -1.07863047e-02, -4.90138778e-03, 5.05040985e-03, -2.0417247e-03, 4.8450418e-04, -7.16652439e-05, 6.4944044e-06, -3.30179037e-07, 7.21400356e-09, 0.0),
    14: (0.0, 1.60287825e-01, -1.01841286e-01, 4.09766423e-02, -1.16894291e-02, 2.36975848e-03, -3.26624951e-04, 2.74807354e-05, -9.02361534e-07, -6.59408445e-08, 8.79190885e-09, -3.86738947e-10, 6.34050804e-12, 0.0),
    15: (0.0, -4.84862247e-02, -2.3097837e-02, 3.00888221e-02, -1.69150288e-02, 5.94108803e-03, -1.38162305e-03, 2.19005049e-04, -2.40306897e-05, 1.82586043e-06, -9.43110209e-08, 3.16066089e-09, -6.19806135e-11, 5.39825932e-13),
    16: (-3.7091, -6.4734919e-02, 2.37756369e-02, -6.67035364e-03, 1.31457679e-03, -1.8097306e-04, 1.74432485e-05, -1.1669049e-06, 5.31950344e-08, -1.61415004e-09, 3.18694412e-11, -3.98916235e-13, 2.70080175e-15, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12044829B2/embodiment-6")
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
