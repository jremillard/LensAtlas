"""US12372754B2/embodiment-3: miniature camera lens, 6 elements, 0.56 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.56 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.205, 0.599, (1.804, 46.5)),  # 1
    (0.929, 0.987, None),
    (-1.83, 0.45, (1.544, 56)),
    (11.644, 0.063, None),
    (48.596, 0.508, (1.671, 19.2)),  # 5
    (-1.587, 0.244, None),
    (INF, -0.008, None),  # 7: stop
    (0.974, 0.501, (1.544, 56)),
    (-0.686, 0.08, None),
    (-0.374, 0.263, (1.661, 20.4)),  # 10
    (-1.217, 0.033, None),
    (0.781, 0.529, (1.544, 56)),
    (6.416, 0.319, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.23, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (1.9454, -2.9584e-02, 4.0036e-02, 1.1027e-02, -2.6033e-02, -1.339e-02, 8.7168e-05, -3.0969e-02, -2.5949e-03, 0.0),
    4: (-99.802, -1.0701e-01, -1.7851e-01, -2.2414e-01, 5.6455e-02, 1.6112e-02, -6.6946e-02, 1.6634e-01, 4.5795e-01, 0.0),
    5: (-49.085, 7.946e-02, -6.1443e-02, -1.1873e-02, -1.1873e-02, 1.8213e-01, 2.406e-01, -2.046e+00, -1.2971e+00, 0.0),
    6: (-14.001, -1.0936e-01, 5.094e-01, 5.8307e-02, 7.4341e-01, 1.985e+00, -6.9086e+00, -8.8302e+00, -3.1474e+00, 0.0),
    8: (-32.569, 3.6013e+00, -4.1121e+01, 3.0725e+02, -1.5098e+03, 2.6493e+03, -1.3975e+04, 2.0953e+04, 3.5251e+04, 0.0),
    9: (-5.5802, -4.0295e+00, 1.7463e+01, -8.9997e+01, 1.7991e+02, -1.2667e+02, -1.1681e+03, 2.8033e+03, 6.4678e+02, 0.0),
    10: (-4.2783, -5.1224e+00, 5.7462e+01, -3.5089e+02, 8.6383e+02, -1.7042e+02, -5.7153e+01, 2.5812e+02, 1.0726e+03, 0.0),
    11: (-11.665, 9.2465e-01, 5.9229e+00, -2.6681e+01, 2.5982e+01, 1.9945e+01, 2.2944e+02, -3.5149e+02, 4.4141e+00, 0.0),
    12: (-3.2162, -3.9228e-01, 3.3962e+00, -1.1342e+01, 1.9e+01, -5.8409e+00, -3.3914e+01, 4.0052e+01, -2.6468e-01, -1.9879e-01),
    13: (-99.807, 1.4038e-01, -4.3512e-01, 2.9703e+00, -2.3991e+00, -8.3769e+00, 7.7273e+00, 5.1616e+00, -1.229e+00, -5.832e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372754B2/embodiment-3")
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
