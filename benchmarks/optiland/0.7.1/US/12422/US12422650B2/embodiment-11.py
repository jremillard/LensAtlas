"""US12422650B2/embodiment-11: miniature camera lens, 5 elements, 2.25 mm, f/2.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.25 / 2.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.6629, 1.05, (1.544, 55.8)),  # 1
    (-1.498, 0.09, None),
    (INF, 0.0, None),  # 3: stop
    (INF, 2.0, (1.945, 17.9)),
    (INF, 0.01, None),  # 5
    (INF, 0.12, None),
    (2.5252, 0.847, (1.544, 56)),
    (-2.009, -0.34, None),
    (INF, 0.43, None),
    (12.7339, 0.23, (1.698, 14.5)),  # 10
    (3.5741, 0.35, None),
    (-0.8681, 0.285, (1.587, 28.3)),
    (-5.0697, 0.09, None),
    (0.527, 0.32, (1.543, 56.5)),
    (0.7663, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.414, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (0.342279, 1.7297472e-02, 2.0650727e-01, -1.1706802e+00, 4.282185e+00, -9.418479e+00, 1.2236508e+01, -8.6343334e+00, 2.5489058e+00, 0.0, 0.0),
    2: (0.617655, 1.174999e-01, -3.2350931e-01, 2.9249697e+00, -1.3915282e+01, 3.8091191e+01, -5.8579941e+01, 4.6001451e+01, -1.3710412e+01, 0.0, 0.0),
    7: (0.0429858, 6.1965424e-02, 2.9589984e-02, -3.0026074e-01, 7.3689901e-01, -1.065038e+00, 8.9871701e-01, -4.1555266e-01, 7.6917042e-02, 0.0, 0.0),
    8: (0.298217, -5.4657589e-02, 1.0666176e+00, -4.1838311e+00, 8.8860186e+00, -1.1440285e+01, 9.2211652e+00, -4.5999992e+00, 1.3065412e+00, -1.6238478e-01, 0.0),
    10: (26.2092, -3.944671e-01, 2.3366152e+00, -8.582177e+00, 1.7291638e+01, -2.0807923e+01, 1.5753992e+01, -7.5684486e+00, 2.1771381e+00, -2.9158949e-01, 0.0),
    11: (-28.3196, -1.3140561e-01, 1.6759481e+00, -6.2406409e+00, 1.215847e+01, -1.436864e+01, 1.0552089e+01, -4.413629e+00, 7.9443042e-01, 0.0, 0.0),
    12: (-12.1679, 6.9172504e-02, 4.9931377e-01, -1.8385584e+00, 4.6504717e+00, -8.8407418e+00, 1.0915544e+01, -7.8867638e+00, 3.0587296e+00, -5.0076257e-01, 0.0),
    13: (-6.20511, -4.8531808e-01, 6.9613821e-01, 2.8702021e+00, -1.8903134e+01, 5.4772563e+01, -9.6538181e+01, 1.0827417e+02, -7.5266991e+01, 2.9537756e+01, -4.9898879e+00),
    14: (-3.44963, 2.6457616e-01, -2.675822e+00, 4.9255289e+00, -7.5286853e+00, 1.5501029e+01, -3.0152518e+01, 3.8537761e+01, -2.9615191e+01, 1.2673782e+01, -2.3670668e+00),
    15: (-2.94895, 6.64677e-01, -4.6126161e+00, 1.1626586e+01, -1.8158477e+01, 1.9131953e+01, -1.3867842e+01, 6.8459694e+00, -2.2039338e+00, 4.173069e-01, -3.5209197e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422650B2/embodiment-11")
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
