"""US9128266B2/embodiment-5: miniature camera lens, 5 elements, 2.51 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.51 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.779, 0.265, (1.544, 55.9)),  # 1
    (-2.852, 0.0, None),
    (INF, 0.05, None),  # 3: stop
    (15.949, 0.349, (1.544, 55.9)),
    (-10.481, 0.307, None),  # 5
    (-2.188, 0.2, (1.65, 21.4)),
    (-3.099, 0.133, None),
    (-1.326, 0.515, (1.544, 55.9)),
    (-1.235, 0.162, None),
    (0.911, 0.506, (1.535, 55.7)),  # 10
    (0.807, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (26.387, -1.629e-01, 4.3676e-01, -2.8716e+00, 1.6116e+01, -4.4641e+01, 6.3982e+01, -3.6719e+01),
    2: (-6.0994, -5.3198e-03, 4.2746e-01, 1.3356e+00, -1.0302e+01, 2.955e+01, -2.2166e+01, -6.939e+00),
    4: (-20.0, -6.4074e-02, 4.3424e-01, -5.84e-01, -8.0257e+00, 2.8429e+01, -4.0899e+01, 1.4223e+01),
    5: (-20.0, -5.227e-01, -2.5881e-01, 6.9108e-01, -5.0213e+00, 1.1842e+01, -1.2005e+01, 2.0781e+00),
    6: (6.2564, -5.1579e-01, -1.012e+00, 3.1399e+00, -6.721e+00, 2.4503e+01, -3.5358e+01, 1.7948e+01),
    7: (0.85914, -5.195e-02, 6.457e-01, -3.907e+00, 8.7331e+00, -9.5658e+00, 4.847e+00, -5.3548e-01),
    8: (-3.0218, 4.1714e-01, 1.3601e+00, -6.8153e+00, 1.297e+01, -1.352e+01, 7.4613e+00, -1.7935e+00),
    9: (0.0074024, -2.3934e-01, 9.0475e-01, -6.2498e-01, 9.2376e-02, 3.5387e-01, -3.7327e-01, 1.215e-01),
    10: (-3.6289, -3.1398e-01, 3.2812e-01, -3.0533e-01, 1.9197e-01, -7.0495e-02, 1.4033e-02, -1.2023e-03),
    11: (-2.0669, -3.1044e-01, 2.6012e-01, -1.6582e-01, 7.1397e-02, -1.9708e-02, 3.1616e-03, -2.2228e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9128266B2/embodiment-5")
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
