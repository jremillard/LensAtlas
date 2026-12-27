"""US9036274B2/embodiment-8: miniature camera lens, 5 elements, 2.2 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.2 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.133, None),  # 1: stop
    (1.142, 0.342, (1.603, 42.5)),
    (2.232, 0.105, None),
    (2.191, 0.232, (1.65, 21.4)),
    (1.168, 0.085, None),  # 5
    (2.442, 0.483, (1.535, 56.3)),
    (-1.135, 0.218, None),
    (-0.483, 0.28, (1.614, 25.6)),
    (-0.668, 0.032, None),
    (0.873, 0.349, (1.53, 55.8)),  # 10
    (0.664, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.261, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20554, 7.0555e-03, 4.4681e-01, -1.685e+00, 3.6247e+00, -1.5178e-01, -7.2016e+00, 0.0),
    3: (-20.109, -9.7472e-02, 1.4952e-02, 5.0558e-01, -5.2048e+00, 2.9802e+00, -7.196e+00, 0.0),
    4: (-18.719, -8.1067e-01, 6.1061e-02, 1.8347e+00, -8.8175e+00, -6.7636e-01, 1.4339e+01, 0.0),
    5: (-0.86176, -7.7746e-01, 3.4526e-01, -1.3118e-01, 4.1469e-01, -1.8362e+00, 5.6871e+00, 0.0),
    6: (8.5482, -1.6269e-01, -5.8568e-01, -1.1846e-01, 1.0407e+00, 1.1692e+00, -7.3834e-01, -1.3951e+00),
    7: (-0.020535, -3.5609e-02, 2.485e-01, -8.4462e-01, 6.3342e-01, 3.0684e+00, -2.3998e-02, 0.0),
    8: (-2.8049, -3.0548e-01, -5.4295e-01, 1.7931e+00, -8.4408e-01, 1.8435e+00, 2.4085e+00, -5.0153e+00),
    9: (-0.7532, 5.6519e-01, -6.958e-01, 4.4087e-01, 6.4118e-01, 2.6221e-02, -4.491e-01, 4.3316e-01),
    10: (-7.3875, -5.4482e-01, 7.7136e-02, -1.1528e-01, 2.8179e-02, 1.2598e-01, 1.931e-01, -1.6614e-01),
    11: (-4.4518, -3.2314e-01, 1.411e-01, -6.3576e-02, 1.0014e-02, 6.7136e-03, -3.1914e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9036274B2/embodiment-8")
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
