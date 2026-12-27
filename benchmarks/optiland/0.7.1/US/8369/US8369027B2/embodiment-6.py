"""US8369027B2/embodiment-6: miniature camera lens, 5 elements, 3.19 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.19 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.43295, 0.528, (1.544, 55.9)),  # 1
    (-52.7057, 0.015, None),
    (INF, 0.045, None),  # 3: stop
    (7.0616, 0.25, (1.64, 23.3)),
    (2.49826, 0.431, None),  # 5
    (-4.239, 0.25, (1.583, 30.2)),
    (7.4037, 0.07, None),
    (-97.6513, 0.856, (1.544, 55.9)),
    (-0.5892, 0.109, None),
    (-2.63083, 0.359, (1.535, 56.3)),  # 10
    (0.86256, 0.55, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.475, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.65156, 2.97823e-01, -4.16867e-01, 3.48538e-01, 1.95057e-01, -1.21037e+00, 1.0231e+00, -1.19755e-01),
    2: (-1.0, -3.66896e-01, 1.25277e+00, -2.70328e+00, 3.37099e+00, -3.00849e+00, 2.67001e+00, -1.08741e+00),
    4: (-1.0, -4.25115e-01, 1.89048e+00, -3.84059e+00, 4.36247e+00, 3.15948e-01, -6.95011e+00, 6.85884e+00),
    5: (-0.565143, -9.71402e-02, 2.36557e-01, 1.40692e+00, -4.20303e+00, 4.79622e+00, -4.58206e-01, 0.0),
    6: (12.0307, -3.07523e-01, -6.22309e-01, 4.65506e-01, 2.40956e+00, -2.51988e+00, 6.83238e-01, -2.7378e-01),
    7: (-18.6198, -4.86429e-01, 3.93367e-01, -5.84639e-01, 1.0006e+00, -5.58356e-01, 4.95025e-02, 0.0),
    8: (-1.0, -4.62613e-01, 9.97127e-01, -1.21777e+00, 1.10602e+00, -6.74293e-01, 2.26875e-01, -4.98836e-02),
    9: (-3.17859, -3.52424e-01, 4.74387e-01, -4.17172e-01, 4.17674e-01, -2.22559e-01, 2.96937e-02, 3.66428e-03),
    10: (-1.0, 2.17224e-02, 6.80924e-03, 3.23102e-02, -4.61157e-02, 2.96884e-02, -9.79474e-03, 1.27148e-03),
    11: (-9.19941, -1.49123e-01, 1.15992e-01, -6.89489e-02, 2.59581e-02, -5.37592e-03, 4.53625e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8369027B2/embodiment-6")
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
