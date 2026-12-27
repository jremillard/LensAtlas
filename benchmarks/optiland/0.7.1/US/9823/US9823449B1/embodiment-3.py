"""US9823449B1/embodiment-3: miniature camera lens, 5 elements, 6.5 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.5 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.56, 1.08, (1.535, 56)),  # 1
    (-4.81, 0.05, None),
    (-5.5, 0.23, (1.609, 26)),
    (2.93, 0.23, None),
    (INF, 0.85, None),  # 5: stop
    (12.98, 0.23, (1.535, 56)),
    (5.11, 1.04, None),
    (-3.32, 0.25, (1.545, 56)),
    (-35.18, 0.06, None),
    (9.2, 0.68, (1.643, 22)),  # 10
    (108.0, 0.26, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.48212, 1.6594e-02, 5.5809e-03, 2.5888e-03, -2.1584e-04, 4.8463e-04, 1.475e-04, 0.0),
    2: (7.3648, 8.979e-02, -4.2933e-02, 3.2145e-02, -1.5469e-02, 3.4699e-03, 0.0, 0.0),
    3: (-5.3209, 3.8395e-02, 1.5821e-02, -1.3972e-02, 5.0034e-03, 2.5795e-04, 0.0, 0.0),
    4: (-10.0, 4.517e-02, 4.8673e-02, 6.4521e-02, -1.2341e-01, 1.0435e-01, 7.3002e-03, 0.0),
    6: (-39.452, -1.9681e-01, 8.6147e-02, -3.2731e-02, 4.4601e-02, 2.5695e-02, -3.151e-02, 0.0),
    7: (-21.299, -1.4614e-01, 1.0288e-01, -6.8874e-02, 1.1407e-01, -6.6362e-02, 1.4714e-02, 0.0),
    8: (3.081, 4.2001e-02, -1.4166e-01, 9.6919e-02, -3.4081e-02, 8.8853e-04, 2.1188e-03, 0.0),
    9: (30.451, 5.1607e-02, -1.1152e-01, 7.1479e-02, -3.1721e-02, 7.9845e-03, -1.0383e-03, 5.2267e-05),
    10: (-30.0, -5.14e-02, 3.2509e-02, -1.6724e-02, 3.8515e-03, -2.9981e-04, 2.2826e-07, 0.0),
    11: (-20.0, -7.7041e-02, 2.357e-02, -3.9972e-03, -3.2628e-04, 3.0058e-04, -5.8486e-05, 4.6753e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823449B1/embodiment-3")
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
