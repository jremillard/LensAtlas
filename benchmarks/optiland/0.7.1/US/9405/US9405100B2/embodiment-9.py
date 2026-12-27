"""US9405100B2/embodiment-9: miniature camera lens, 6 elements, 3.75 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.253, None),  # 1: stop
    (1.472, 0.467, (1.544, 55.9)),
    (13.066, 0.198, None),
    (-5.659, 0.25, (1.65, 21.4)),
    (9.448, 0.209, None),  # 5
    (5.478, 0.478, (1.544, 55.9)),
    (53.006, 0.364, None),
    (-2.418, 0.453, (1.544, 55.9)),
    (-1.083, 0.07, None),
    (-3.228, 0.394, (1.583, 30.2)),  # 10
    (-3.641, 0.247, None),
    (-4.543, 0.579, (1.53, 55.8)),
    (1.829, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.305, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11941, 6.6018e-03, 4.2878e-02, 5.171e-02, -4.7087e-01, 9.3977e-01, -6.4751e-01, 0.0),
    3: (2.6303, 3.8742e-03, 5.6943e-02, -3.0745e-01, 6.9641e-01, -8.8727e-01, 2.6447e-01, 0.0),
    4: (-1.0, 6.5278e-03, 2.761e-01, -1.004e+00, 2.1186e+00, -2.6876e+00, 1.2659e+00, 0.0),
    5: (-14.392, -4.8042e-02, 4.5649e-01, -1.0431e+00, 1.7683e+00, -1.7285e+00, 7.3759e-01, 0.0),
    6: (-7.3165, -2.3979e-01, 2.5499e-01, -4.7326e-01, 6.5137e-01, -4.7999e-01, 1.5835e-01, 0.0),
    7: (-20.0, -1.3984e-01, -2.3033e-02, 3.4853e-02, -1.8006e-03, -1.6335e-03, 0.0, 0.0),
    8: (-0.56564, -5.3796e-02, -1.0996e-01, -8.8751e-03, 2.5706e-01, -1.8086e-01, 3.5756e-02, 0.0),
    9: (-1.0158, 9.5124e-02, -1.9462e-01, 1.2004e-01, 2.3369e-02, -1.9355e-02, 1.0974e-03, 0.0),
    10: (-24.737, -3.6509e-02, -6.7899e-03, 1.057e-03, -1.8894e-03, 2.5699e-05, 0.0, 0.0),
    11: (-15.837, -2.299e-02, 8.0124e-04, -5.6126e-04, 3.4463e-04, -1.914e-04, 0.0, 0.0),
    12: (-50.0, -1.4338e-01, -1.0711e-02, 9.8961e-02, -7.7641e-02, 2.7727e-02, -4.7428e-03, 3.1657e-04),
    13: (-3.4499, -1.515e-01, 7.9095e-02, -2.9464e-02, 7.2539e-03, -1.2081e-03, 1.2009e-04, -5.121e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9405100B2/embodiment-9")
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
