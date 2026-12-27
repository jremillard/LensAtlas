"""US8675289B2/embodiment-6: miniature camera lens, 5 elements, 2.96 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.96 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.11, None),  # 1: stop
    (1.52902, 0.465, (1.544, 55.9)),
    (-28.5714, 0.154, None),
    (-10.2355, 0.25, (1.64, 23.3)),
    (2.05275, 0.097, None),  # 5
    (7.3097, 0.447, (1.544, 55.9)),
    (-1.27007, 0.377, None),
    (-0.61665, 0.28, (1.535, 56.3)),
    (-0.73833, 0.225, None),
    (1.9188, 0.579, (1.535, 56.3)),  # 10
    (0.92121, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.242175, -2.09392e-03, 3.20986e-02, -3.45059e-01, 9.97665e-01, -1.85942e+00, 8.04918e-02, 0.0),
    3: (-29.9984, -1.38455e-01, 3.0519e-02, -4.06044e-01, 5.86797e-02, -1.08277e+00, -1.27404e-01, 0.0),
    4: (-1.0, -5.3951e-01, 7.68908e-01, -1.47802e+00, 6.79556e-01, -1.09508e+00, 7.70591e-02, 0.0),
    5: (-27.6771, -2.50311e-01, 3.97501e-01, -5.64359e-01, -2.20395e-02, -3.84019e-04, 4.63797e-02, 0.0),
    6: (-30.0, -2.68877e-01, 6.58077e-02, 6.16206e-01, -3.22952e-01, -1.69352e+00, 2.96602e+00, -1.60161e+00),
    7: (0.741673, 7.80998e-02, -3.38031e-02, 1.21518e-01, 7.269e-01, -4.88386e-01, 8.35793e-02, 0.0),
    8: (-2.25439, 1.02221e-01, -7.43036e-01, 1.3893e+00, -1.19669e+00, 1.77515e-01, 4.12882e-01, -3.62974e-01),
    9: (-0.730217, 4.38051e-01, -3.80411e-01, 1.21996e-01, 2.1847e-01, -1.20137e-01, -1.50584e-01, 1.30669e-01),
    10: (-28.667, -2.68267e-01, 8.566e-02, -5.20278e-02, 1.19296e-02, 4.99653e-03, -6.10007e-04, -1.41015e-04),
    11: (-7.22964, -1.15315e-01, 4.98727e-02, -2.27633e-02, 5.86166e-03, -8.49509e-04, 5.92286e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8675289B2/embodiment-6")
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
