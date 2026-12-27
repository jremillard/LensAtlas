"""US9645359B2/embodiment-4: miniature camera lens, 6 elements, 1.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.80354, 0.900431, (1.565, 58)),  # 1
    (1.9045, 3.614206, None),
    (4.02666, 0.98387, (1.65, 21.4)),
    (4.95498, 0.607146, None),
    (INF, 0.013759, None),  # 5: stop
    (5.48435, 2.099089, (1.565, 58)),
    (-1.9303, 0.049996, None),
    (-9.65896, 0.275138, (1.65, 21.4)),
    (21.00028, 0.409845, None),
    (-10.72, 1.348959, (1.565, 58)),  # 10
    (-4.58508, 1.62446, None),
    (3.12747, 0.775098, (1.65, 21.4)),
    (2.69211, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.072182, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-14.923953, 3.00321e-03, -1.95765e-04, 4.40544e-06, 4.09593e-08, -3.48139e-09, 4.39884e-11),
    3: (-1.545733, -8.83606e-04, 1.30352e-03, -1.3609e-04, -1.36686e-06, 3.45826e-10, -7.56369e-12),
    4: (1.606556, 1.36873e-02, 1.42238e-03, 4.13337e-04, 5.66462e-06, 1.09523e-10, -7.03417e-12),
    5: (11.746893, 3.60605e-02, 7.04286e-03, 4.12159e-03, -7.69316e-05, -6.90636e-09, -8.2168e-12),
    6: (-12.152648, 2.6008e-02, 1.22129e-03, -3.46058e-03, -1.17136e-04, -7.00247e-09, -8.21584e-12),
    7: (-0.899451, 5.3873e-03, 5.19589e-04, -1.16996e-03, 5.78884e-04, -5.70993e-09, -8.1152e-12),
    8: (10.670428, -4.70155e-02, -4.69167e-03, -5.34117e-04, -8.11247e-04, -7.87837e-09, -8.35936e-12),
    9: (48.334295, -1.69719e-02, 1.84997e-03, 2.04619e-04, -7.70103e-05, 1.70088e-09, -6.86315e-12),
    10: (15.302725, 1.65338e-02, 7.43704e-04, -3.77034e-04, 4.54899e-05, -2.26373e-08, 2.55333e-11),
    11: (0.628696, -9.63779e-03, 1.64466e-03, -3.24002e-04, 2.54056e-05, 6.56173e-06, -2.37713e-11),
    12: (-7.403305, -3.57786e-02, -1.61391e-02, 3.0698e-03, -1.34801e-04, -2.81332e-09, -1.57334e-11),
    13: (-4.578007, -4.10993e-02, 6.68948e-03, -8.55436e-04, 5.24931e-05, -1.11267e-06, -9.52615e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9645359B2/embodiment-4")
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
