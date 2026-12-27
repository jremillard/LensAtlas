"""US10656382B2/embodiment-1: wide-angle lens, 5 elements, 1.51 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.51 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.44, 0.528, (1.544, 56)),  # 1
    (1.687, 0.559, None),
    (INF, 0.035, None),  # 3: stop
    (4.433, 0.718, (1.544, 56)),
    (-0.966, 0.03, None),  # 5
    (2.899, 0.25, (1.66, 20.4)),
    (1.341, 0.161, None),
    (-82.165, 1.107, (1.544, 56)),
    (-0.782, 0.035, None),
    (1.193, 0.32, (1.66, 20.4)),  # 10
    (0.564, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 2.7889e-01, -2.0466e-01, 1.4844e-01, -5.8969e-02, 7.6045e-03, 0.0, 0.0),
    2: (-7.9054, 8.7801e-01, -4.4075e-01, 1.0292e+00, 0.0, 0.0, 0.0, 0.0),
    4: (-16.984, -2.7662e-02, -5.3521e-01, 1.5938e+00, -5.8842e+00, 0.0, 0.0, 0.0),
    5: (-1.8483, -1.9978e-01, 2.7142e-01, -1.9106e+00, 3.3692e+00, -3.7057e+00, 0.0, 0.0),
    6: (-44.591, -2.9165e-01, 3.8186e-01, -6.7685e-01, 4.1697e-01, -2.3713e-01, 0.0, 0.0),
    7: (-5.6444, -2.3033e-01, 3.4341e-01, -3.6834e-01, 1.7266e-01, -4.2467e-02, 0.0, 0.0),
    8: (-88.543, 2.5626e-01, -6.1306e-01, 1.0614e+00, -1.0921e+00, 6.1182e-01, -1.4104e-01, 0.0),
    9: (-1.4101, -2.8162e-01, 1.8935e+00, -5.3484e+00, 8.3381e+00, -7.3425e+00, 3.4194e+00, -6.4937e-01),
    10: (-15.074, -7.6094e-01, 6.7423e-01, -5.7212e-01, 5.9595e-01, -5.3249e-01, 2.3629e-01, -3.7446e-02),
    11: (-4.1486, -6.7171e-01, 7.7357e-01, -5.8093e-01, 2.8904e-01, -9.4106e-02, 1.7761e-02, -1.4443e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656382B2/embodiment-1")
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
