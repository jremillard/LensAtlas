"""US11754806B2/example-2: miniature camera lens, 8 elements, 8.1 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.1 / 3.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.567, 0.3, (1.6707, 19.2)),  # 1
    (2.422, 0.31, None),
    (INF, -0.28, None),  # 3: stop
    (2.065, 0.479, (1.5445, 56.4)),
    (1.827, 0.03, None),  # 5
    (1.725, 0.651, (1.5445, 56.4)),
    (15.724, 0.052, None),
    (3.823, 0.25, (1.6707, 19.2)),
    (3.939, 1.529, None),
    (-16.209, 0.472, (1.6503, 21.5)),  # 10
    (-13.155, 0.095, None),
    (-3.946, 0.291, (1.5348, 55.7)),
    (-4.368, 0.373, None),
    (-1.804, 0.341, (1.6707, 19.2)),
    (-1.891, 0.061, None),  # 15
    (4.193, 0.306, (1.5348, 55.7)),
    (1.996, 0.083, None),
    (INF, 0.133, (1.5168, 64.2)),
    (INF, 2.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -3.746e-02, -2.863e-02, 2.483e-02, -1.566e-02, 8.597e-03, -2.237e-03, -3.411e-04, 2.803e-04, -2.911e-05),
    2: (0.0, -6.026e-02, -3.351e-02, 2.704e-02, -1.249e-02, 9.023e-03, -5.657e-03, 1.851e-03, -3.361e-04, 5.056e-05),
    4: (-4.087, 1.56e-02, -2.67e-03, 4.277e-02, -8.226e-02, 7.691e-02, -3.748e-02, 8.96e-03, -1.075e-03, 8.651e-05),
    5: (-1.039, -1.731e-01, 1.286e-01, -5.683e-02, 1.614e-02, 5.787e-03, -1.197e-02, 4.254e-03, -3.11e-03, 1.441e-03),
    6: (-3.628, -3.853e-02, 2.766e-02, 3.228e-02, -5.968e-02, 6.455e-02, -3.356e-02, 2.59e-03, -3.676e-03, 2.943e-03),
    7: (0.0, 3.483e-03, -4.485e-02, 1.247e-01, -1.224e-01, 9.944e-02, -5.996e-02, -2.665e-03, -1.687e-03, 1.061e-02),
    8: (-10.93, -5.82e-02, -1.807e-02, 1.036e-01, -7.789e-02, 5.099e-02, -4.721e-02, 8.025e-04, 8.624e-03, 5.051e-03),
    9: (-27.49, -2.213e-03, 7.699e-03, -3.69e-02, 1.277e-01, -1.356e-01, 6.492e-02, -2.588e-02, 1.498e-02, -1.179e-03),
    10: (0.0, -1.623e-01, 4.334e-01, -9.633e-01, 1.226e+00, -9.775e-01, 5.01e-01, -1.729e-01, 4.166e-02, -5.976e-03),
    11: (0.0, -5.914e-01, 1.515e+00, -2.35e+00, 2.172e+00, -1.332e+00, 5.648e-01, -1.544e-01, 2.354e-02, -1.881e-03),
    12: (0.0, -6.916e-01, 1.779e+00, -2.484e+00, 2.058e+00, -1.126e+00, 4.376e-01, -1.106e-01, 1.457e-02, -1.036e-03),
    13: (0.0, -1.557e-02, -1.491e-01, 3.432e-01, -3.956e-01, 2.862e-01, -1.344e-01, 3.971e-02, -6.067e-03, 2.178e-04),
    14: (0.0, 3.15e-01, -6.235e-01, 6.451e-01, -4.263e-01, 1.956e-01, -5.826e-02, 1.068e-02, -1.348e-03, 1.05e-04),
    15: (0.0, 3.498e-01, -4.713e-01, 3.685e-01, -1.817e-01, 6.291e-02, -1.475e-02, 2.126e-03, -2.001e-04, 1.591e-05),
    16: (3.595, -1.2e-01, -2.218e-02, 1.883e-02, -1.631e-03, -9.678e-04, 1.819e-04, -1.822e-05, -1.475e-06, 2.038e-06),
    17: (-18.33, -8.249e-02, 1.033e-02, 4.67e-03, -3.381e-03, 9.13e-04, -1.131e-04, 4.254e-06, -1.911e-06, 4.682e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11754806B2/example-2")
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
