"""US9429737B2/embodiment-8: miniature camera lens, 6 elements, 3.63 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.63 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.352, 0.33, (1.566, 61.1)),  # 1
    (11.624, 0.039, None),
    (INF, 0.039, None),  # 3: stop
    (2.448, 0.358, (1.544, 55.9)),
    (4.806, 0.254, None),  # 5
    (-66.196, 0.405, (1.535, 56.3)),
    (-3.73, 0.247, None),
    (-0.905, 0.285, (1.64, 23.3)),
    (-2.434, 0.03, None),
    (1.26, 0.35, (1.535, 56.3)),  # 10
    (4.436, 0.422, None),
    (2.78, 1.005, (1.535, 56.3)),
    (1.649, 0.492, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.372, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.7194, -2.8508e-02, 2.595e-02, -3.7787e-02, 4.9944e-02, -2.537e-02, 0.0, 0.0),
    2: (-20.0, -2.4761e-01, 7.2404e-01, -1.3053e+00, 1.3461e+00, -6.0736e-01, 0.0, 0.0),
    4: (-5.8614, -2.9014e-01, 7.2707e-01, -1.4862e+00, 1.4898e+00, -7.9996e-01, 0.0, 0.0),
    5: (-3.7713, -2.3899e-01, -5.775e-02, 1.483e-02, -2.8004e-01, 4.1709e-01, -1.7952e-01, 0.0),
    6: (-20.0, -1.6338e-01, -1.3753e-01, -4.4621e-02, 2.467e-01, -2.1857e-01, 1.5519e-01, 0.0),
    7: (-1.9327, -1.4872e-01, -1.4627e-01, 2.7935e-02, 1.6575e-01, -1.8298e-01, 9.2114e-02, 0.0),
    8: (-4.525, -3.6769e-01, 3.875e-02, 5.6229e-01, -6.5083e-01, 4.6041e-01, -1.5086e-01, 0.0),
    9: (2.4065, -2.9794e-01, 3.0649e-01, 7.9559e-03, -9.7567e-02, 9.1247e-02, -2.3962e-02, 0.0),
    10: (-9.5599, 7.8826e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (3.0, 1.7557e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-20.0, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-2.8042, -1.8222e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429737B2/embodiment-8")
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
