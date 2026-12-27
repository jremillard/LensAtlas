"""US12591115B2/embodiment-5: miniature camera lens, 5 elements, 2.76 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.76 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (1.48183, 0.655, (1.545, 56.1)),
    (5.4062, 0.131, None),
    (INF, 0.122, None),
    (-7.5047, 0.395, (1.669, 19.5)),  # 5
    (-69.1461, 0.026, None),
    (INF, 0.082, None),
    (-3.4503, 0.525, (1.544, 56)),
    (-3.9833, 0.035, None),
    (1.9825, 0.28, (1.544, 56)),  # 10
    (7.1882, 0.287, None),
    (0.68876, 0.295, (1.534, 56)),
    (0.53094, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.349, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0, -2.32655035e-02, 4.72514367e-01, -5.70266694e+00, 3.87955738e+01, -1.4937831e+02, 3.21653494e+02, -3.6119899e+02, 1.64507508e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 2.02289283e-01, -3.94347713e+00, 2.48949841e+01, -4.77555273e+01, -2.94264368e+02, 2.02564171e+03, -5.16289085e+03, 6.21939627e+03, -2.93432952e+03, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 9.49535836e-02, -4.58090689e+00, 3.37642057e+01, -1.52070014e+02, 3.88612763e+02, -5.29780384e+02, 2.99275518e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 2.77560604e-01, -2.0428251e+00, 7.57465606e+00, -1.81125429e+01, 2.85607068e+01, -3.03181315e+01, 1.99010296e+01, -5.96189303e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 2.08795315e-01, -1.55682877e-02, -3.92639298e+00, 2.09722874e+01, -5.20313556e+01, 7.27049122e+01, -5.90907938e+01, 2.62481549e+01, -4.97162534e+00, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.72723528e-01, -3.69956769e+00, 1.38271256e+01, -3.20930944e+01, 5.23444935e+01, -6.0374215e+01, 4.8288926e+01, -2.53228357e+01, 7.74760946e+00, -1.03882389e+00, 0.0, 0.0, 0.0),
    10: (0.0, 7.19051658e-01, -2.8536571e+00, 8.24879268e+00, -1.93272795e+01, 3.15398252e+01, -3.4973407e+01, 2.65732277e+01, -1.39456629e+01, 5.04551236e+00, -1.23571451e+00, 1.95732151e-01, -1.81058744e-02, 7.43271016e-04),
    11: (0.0, -7.39188229e-03, 3.82605526e+00, -1.46480495e+01, 2.83761175e+01, -3.51272775e+01, 2.9964939e+01, -1.81548708e+01, 7.87678009e+00, -2.42782124e+00, 5.18306178e-01, -7.2766525e-02, 6.03669272e-03, -2.24053992e-04),
    12: (-1.01542, -1.50666319e+00, 2.1540679e+00, -2.76637462e+00, 2.42973327e+00, -1.07971124e+00, -6.05206788e-02, 3.67541301e-01, -2.26827355e-01, 7.61697742e-02, -1.58610162e-02, 2.05051925e-03, -1.51623355e-04, 4.92202587e-06),
    13: (-1.00153, -1.66668102e+00, 2.53087522e+00, -3.25186403e+00, 3.16951242e+00, -2.27077455e+00, 1.19210173e+00, -4.57423975e-01, 1.27174971e-01, -2.5171506e-02, 3.43741641e-03, -3.06145883e-04, 1.5910307e-05, -3.63292024e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12591115B2/embodiment-5")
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
