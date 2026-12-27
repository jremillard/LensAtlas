"""US9726858B2/embodiment-8: miniature camera lens, 6 elements, 8.22 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.22 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.084, 1.161, (1.544, 55.9)),  # 1
    (-10.017, 0.035, None),
    (INF, 0.037, None),  # 3: stop
    (29.503, 0.403, (1.639, 23.5)),
    (3.147, 0.476, None),  # 5
    (66.502, 0.369, (1.544, 55.9)),
    (5.999, 1.005, None),
    (-32.395, 0.89, (1.514, 56.8)),
    (-15.794, 0.654, None),
    (-10.305, 0.538, (1.65, 21.4)),  # 10
    (-5.035, 0.287, None),
    (-3.266, 0.454, (1.535, 55.7)),
    (-24.977, 0.6, None),
    (INF, 0.28, (1.517, 64.2)),
    (INF, 0.513, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.14948, 5.0546e-03, -2.3207e-03, 4.7375e-03, -2.8541e-03, 6.875e-04, 0.0),
    2: (-32.92, 1.2545e-03, 2.4069e-02, -2.0502e-02, 1.1152e-02, -2.302e-03, 0.0),
    4: (-54.431, -4.4524e-02, 6.6924e-02, -3.8033e-02, 1.8586e-02, -4.8195e-03, 0.0),
    5: (0.43644, -4.8297e-02, 9.0658e-02, -5.4503e-02, 5.961e-02, -2.2811e-02, 0.0),
    6: (72.256, 3.2461e-02, 2.7135e-02, 2.772e-03, 2.3807e-03, -3.8536e-03, 0.0),
    7: (18.014, 4.3267e-02, 2.9822e-02, -3.508e-02, 2.6032e-02, -9.6263e-03, 0.0),
    8: (-65.135, 3.2821e-03, 2.3665e-03, -3.2968e-04, -1.9637e-05, 0.0, 0.0),
    9: (8.0905, 1.6914e-03, 1.1639e-03, 3.5613e-04, -9.7043e-06, 0.0, 0.0),
    10: (23.301, 1.9234e-02, -2.536e-02, 8.7462e-03, -1.7264e-03, 1.8181e-04, -5.8729e-07),
    11: (-20.741, 4.7222e-03, -2.6174e-02, 1.0374e-02, -2.0701e-03, 1.7627e-04, -1.115e-07),
    12: (-17.252, -1.3404e-01, 7.1202e-02, -1.8493e-02, 2.3822e-03, -1.1652e-04, 1.2989e-07),
    13: (37.102, -9.66e-02, 5.299e-02, -1.427e-02, 2.092e-03, -1.6468e-04, 5.5464e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726858B2/embodiment-8")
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
