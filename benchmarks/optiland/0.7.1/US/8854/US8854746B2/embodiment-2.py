"""US8854746B2/embodiment-2: miniature camera lens, 5 elements, 3.75 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.238, None),  # 1: stop
    (1.748, 0.604, (1.544, 55.9)),
    (-317.089, 0.138, None),
    (-15.32, 0.24, (1.65, 21.4)),
    (4.717, 0.262, None),  # 5
    (5.074, 0.603, (1.535, 55.7)),
    (-147.096, 0.364, None),
    (-2.227, 0.472, (1.583, 30.2)),
    (-1.372, 0.199, None),
    (5.464, 0.87, (1.64, 23.3)),  # 10
    (1.45, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.8736, 1.3597e-01, -8.0289e-02, 1.1225e-01, -1.768e-01, 1.764e-01, -8.3496e-02, 0.0),
    3: (20.0, -1.0285e-02, 4.62e-02, -8.5551e-02, 5.4664e-02, -1.0162e-01, 4.91e-02, 0.0),
    4: (20.0, -7.582e-02, 2.5217e-01, -4.6358e-01, 5.0292e-01, -4.1504e-01, 1.666e-01, 0.0),
    5: (14.936, -1.4931e-01, 3.2479e-01, -5.6948e-01, 6.2597e-01, -4.1229e-01, 1.3959e-01, 0.0),
    6: (-90.0, -7.0856e-02, -8.6337e-02, 1.3212e-01, -1.7947e-01, 9.9593e-02, 0.0, 0.0),
    7: (-10.0, -6.9795e-02, -1.0254e-01, 7.3168e-02, -3.694e-02, 6.8491e-03, 0.0, 0.0),
    8: (-42.943, -3.9339e-01, 7.4355e-01, -1.537e+00, 1.6503e+00, -8.3623e-01, 1.6116e-01, 0.0),
    9: (-8.9291, -5.098e-01, 8.2643e-01, -1.1566e+00, 9.6455e-01, -3.9963e-01, 6.5588e-02, 0.0),
    10: (-1.029, -3.8e-01, 4.1834e-01, -4.6371e-01, 3.8558e-01, -1.9896e-01, 5.3687e-02, -5.6854e-03),
    11: (-8.0846, -8.1561e-02, 3.1509e-02, -9.3893e-03, 1.9077e-03, -3.2232e-04, 3.6431e-05, -1.7307e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8854746B2/embodiment-2")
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
