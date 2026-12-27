"""US9798105B2/embodiment-7: wide-angle lens, 4 elements, 1.28 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.28 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.909, 1.427, (1.544, 56)),  # 1
    (2.969, 1.2, None),
    (-97.794, 2.03, (1.66, 20.4)),
    (66.667, 0.113, None),
    (INF, 0.061, None),  # 5: stop
    (1.496, 1.302, (1.544, 56)),
    (-0.979, 0.05, None),
    (-7.382, 0.518, (1.634, 23.8)),
    (1.806, 0.2, None),
    (INF, 0.42, (1.517, 64.2)),  # 10
    (INF, 0.2, None),
    (INF, 0.6, (1.517, 64.2)),
    (INF, 0.781, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-19.6, 6.1328e-03, -2.4398e-04, 4.4748e-06, 1.8052e-09),
    2: (-15.654, 1.4001e-01, -5.5801e-02, 2.2855e-02, 0.0),
    3: (-50.0, -6.8074e-02, 3.4227e-02, -2.7197e-02, 7.8201e-03),
    4: (-50.0, -1.894e-01, 3.2973e-01, -4.6041e-01, 3.756e-01),
    6: (-5.0318, -5.936e-02, 1.4088e-01, -2.425e-01, 0.0),
    7: (-1.7726, 1.0376e-01, -3.5461e-01, 2.5767e-01, -1.0358e-01),
    8: (45.007, -1.1807e-01, 2.0212e-02, -3.0734e-01, 2.4787e-01),
    9: (-11.637, -7.1008e-02, 4.6189e-02, -4.1066e-02, 1.8282e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798105B2/embodiment-7")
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
