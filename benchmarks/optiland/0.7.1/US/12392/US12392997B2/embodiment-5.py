"""US12392997B2/embodiment-5: miniature camera lens, 6 elements, 3.72 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.72 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.186, None),  # 1: stop
    (1.595, 0.582, (1.546, 56.14)),
    (4.661, 0.082, None),
    (4.38, 0.359, (1.546, 56.14)),
    (11.905, 0.104, None),  # 5
    (-11.376, 0.25, (1.666, 20.37)),
    (45.334, 0.267, None),
    (-36.34, 0.469, (1.645, 23.54)),
    (6.019, 0.213, None),
    (2.792, 0.563, (1.546, 56.14)),  # 10
    (-3.239, 0.335, None),
    (42.968, 0.332, (1.546, 56.14)),
    (1.273, 0.306, None),
    (INF, 0.21, (1.518, 64.17)),
    (INF, 0.405, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.5063, 1.2343e-01, -3.5574e-02, -1.4887e-01, 5.5035e-01, -9.6839e-01, 8.4884e-01, -2.9575e-01, 0.0, 0.0),
    3: (-27.815, 1.7025e-02, -1.5097e-01, 8.6413e-01, -4.0326e+00, 1.2887e+01, -2.5792e+01, 2.9776e+01, -1.7176e+01, 3.7324e+00),
    4: (-29.778, 1.5768e-02, -1.1558e-01, 2.9603e-01, -6.5899e-01, 4.7754e-01, 1.9889e+00, -6.9951e+00, 9.3333e+00, -4.2858e+00),
    5: (-50.0, -1.0198e-01, -3.5503e-01, 5.0015e-01, -4.9904e-01, -5.3923e-01, 4.3659e+00, -6.5371e+00, 3.1102e+00, 0.0),
    6: (-50.0, -2.9724e-02, -4.504e-01, 1.0993e+00, -2.5839e+00, 5.5318e+00, -5.7332e+00, 2.0932e+00, 3.8153e-03, 0.0),
    7: (-50.0, 7.8166e-02, -1.3055e-01, 3.0334e-01, -1.77e-01, 8.3462e-02, -3.5624e-02, 0.0, 0.0, 0.0),
    8: (50.0, -1.1855e-01, 3.1379e-01, -1.1106e+00, 3.1337e+00, -6.4922e+00, 9.0173e+00, -7.9609e+00, 4.0233e+00, -8.8841e-01),
    9: (-40.0, -2.3157e-01, 2.7801e-01, -3.307e-01, 3.3921e-01, -2.6336e-01, 1.4073e-01, -4.8976e-02, 1.047e-02, -1.1096e-03),
    10: (-10.471, -2.6293e-02, -1.1601e-01, 2.6617e-01, -3.5516e-01, 2.9292e-01, -1.5578e-01, 5.0456e-02, -8.7868e-03, 6.1879e-04),
    11: (-40.0, 5.9267e-02, -1.4506e-01, 1.8389e-01, -1.2213e-01, 4.2033e-02, -6.3361e-03, -1.6693e-04, 1.6715e-04, -1.4419e-05),
    12: (-40.0, -3.5643e-01, 1.8077e-01, -2.1699e-02, -4.7093e-03, -2.632e-04, 9.6616e-04, -2.6272e-04, 2.9382e-05, -1.2429e-06),
    13: (-6.6, -2.2035e-01, 1.7447e-01, -1.0091e-01, 4.1607e-02, -1.1985e-02, 2.3053e-03, -2.7954e-04, 1.9344e-05, -5.8448e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12392997B2/embodiment-5")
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
