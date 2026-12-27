"""US8780466B2/embodiment-9: miniature camera lens, 5 elements, 2.12 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.12 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.086, 0.295, (1.53, 55.8)),
    (1.812, 0.073, None),
    (1.353, 0.22, (1.53, 55.8)),
    (1.429, 0.139, None),  # 5
    (-10.582, 0.368, (1.535, 56.3)),
    (-0.988, 0.162, None),
    (-0.507, 0.24, (1.632, 23.4)),
    (-0.771, 0.03, None),
    (0.568, 0.257, (1.53, 55.8)),  # 10
    (0.505, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.458, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.58867, -8.0261e-02, 6.0623e-01, -1.7218e+00, 4.0804e+00, -6.8923e+00, -1.6901e+01, 0.0),
    3: (-66.984, -3.81e-01, 2.1668e-01, 6.7679e-01, -7.2498e+00, 1.1038e+01, 5.6134e+01, 0.0),
    4: (-27.659, -1.0142e+00, -3.8787e-01, 3.4345e+00, -2.7249e+00, 7.5682e+00, -4.9468e+00, 0.0),
    5: (-1.6151, -9.9782e-01, 2.3224e-01, -1.2878e-01, -1.8875e+00, -2.9876e+00, 8.8042e-01, 0.0),
    6: (20.0, -1.2957e-01, -7.5817e-01, -4.7987e-01, -1.5941e-01, -2.9322e-01, -3.9424e+00, -2.1219e+00),
    7: (-0.12163, -1.7851e-01, 4.5005e-01, -6.8514e-01, 1.2719e+00, 4.3919e+00, -1.2342e+00, -4.0841e+00),
    8: (-3.5814, -3.6283e-01, -4.6237e-01, 1.9507e+00, -7.7655e-01, 1.8893e+00, 2.7844e+00, 0.0),
    9: (-0.89916, 6.4676e-01, -8.0417e-01, 3.6074e-01, 7.7822e-01, 2.1894e-01, -1.3331e-01, 1.8339e-01),
    10: (-3.9638, -4.8584e-01, 1.0193e-01, -1.1711e-01, 1.831e-02, 1.1139e-01, 1.6245e-01, -1.4253e-01),
    11: (-3.09, -4.1382e-01, 1.9383e-01, -6.2107e-02, -6.4907e-03, -1.4557e-03, 5.606e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780466B2/embodiment-9")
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
