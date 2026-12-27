"""US8743479B2/embodiment-10: miniature camera lens, 5 elements, 2.72 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.72 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.119, None),  # 1: stop
    (1.52111, 0.375, (1.544, 55.9)),
    (3.8527, 0.198, None),
    (2.77951, 0.24, (1.64, 23.3)),
    (1.31382, 0.081, None),  # 5
    (2.48789, 0.34, (1.544, 55.9)),
    (-5.9319, 0.35, None),
    (-0.71179, 0.269, (1.535, 56.3)),
    (-0.77103, 0.03, None),
    (1.09939, 0.586, (1.544, 55.9)),  # 10
    (1.03029, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.585, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2903, -1.24445e-02, 4.02539e-02, -2.70521e-01, 4.8769e-01, -8.7486e-01, 8.49751e-02, 0.0),
    3: (-9.17947, -1.79935e-01, 1.26443e-01, -5.28797e-01, 2.38249e-02, -5.20547e-02, -1.1916e-01, 0.0),
    4: (-19.0758, -5.35327e-01, 7.22044e-01, -1.7307e+00, 1.23283e+00, -2.3084e-01, 7.98105e-02, 0.0),
    5: (-10.9932, -2.38148e-01, 4.03886e-01, -5.69352e-01, -8.76667e-03, -4.27369e-02, 3.41378e-04, 0.0),
    6: (-29.6123, -1.27335e-01, 6.5222e-02, 5.21279e-01, -5.41786e-01, -1.73783e+00, 3.03029e+00, -1.79891e+00),
    7: (-7.96012, -9.56116e-02, -7.49955e-02, 4.14358e-02, 5.92591e-01, -5.43398e-01, -4.38188e-02, 0.0),
    8: (-3.93249, 8.1973e-02, -7.68706e-01, 1.39921e+00, -1.06005e+00, 1.94314e-01, 4.13561e-01, -3.49791e-01),
    9: (-0.719803, 3.85786e-01, -3.46785e-01, 1.60241e-01, 2.32498e-01, -1.10209e-01, -1.53509e-01, 1.20701e-01),
    10: (-5.2452, -1.45379e-01, 9.23421e-02, -6.52608e-02, 9.03903e-03, 5.31922e-03, -4.98511e-04, -2.40622e-04),
    11: (-5.25486, -7.10028e-02, 2.75651e-02, -1.85563e-02, 5.98868e-03, -9.74003e-04, 6.75367e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743479B2/embodiment-10")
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
