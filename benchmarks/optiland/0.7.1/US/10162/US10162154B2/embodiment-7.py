"""US10162154B2/embodiment-7: miniature camera lens, 5 elements, 3.937 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.937 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (2.105142281, 0.595, (1.515, 56.55)),
    (8.293303076, 0.0, None),
    (INF, 0.265, None),
    (6.678871604, 0.25, (1.642, 22.46)),  # 5
    (3.276862918, 0.179, None),
    (4.971221537, 0.385, (1.545, 55.96)),
    (8.302621709, 0.434, None),
    (-7.430945087, 0.66, (1.545, 55.96)),
    (-1.373691526, 0.411, None),  # 10
    (3.333627173, 0.5, (1.515, 56.55)),
    (1.035513221, 0.52, None),
    (INF, 0.42, (1.517, 64.13)),
    (INF, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-5.146237, 4.430931e-02, 1.009773e-01, -4.727198e-01, 9.593481e-01, -1.097427e+00, 6.571859e-01, -1.65129e-01, 5.170213e-05),
    3: (26.49606, -7.801653e-02, 1.143967e-01, -4.03103e-01, 6.080482e-01, -5.447861e-01, 2.656512e-01, -5.609757e-02, 0.0),
    5: (-89.99811, -7.618206e-02, -5.09735e-02, 1.098913e-01, -3.16645e-01, 3.959901e-01, -2.099102e-01, 4.147883e-02, 0.0),
    6: (-41.55974, 5.604416e-03, -4.750163e-03, -5.689754e-02, 7.691366e-02, -4.880075e-02, 1.935634e-02, -3.814014e-03, 0.0),
    7: (-13.85065, -1.370861e-01, 2.429631e-01, -3.802197e-01, 4.581894e-01, -3.397677e-01, 1.320221e-01, -2.014116e-02, 0.0),
    8: (-90.0, -7.240388e-02, 1.243106e-02, 4.447866e-02, -1.26959e-01, 1.431747e-01, -7.392974e-02, 1.475605e-02, 0.0),
    9: (10.64203, 2.774526e-03, 5.859595e-02, -8.881139e-02, 5.733237e-02, -2.505705e-02, 7.213516e-03, -1.13112e-03, 0.0),
    10: (-3.843838, -6.435869e-02, 1.073403e-01, -7.979532e-02, 3.587614e-02, -1.069071e-02, 1.991295e-03, -1.708531e-04, 0.0),
    11: (-89.99961, -6.042702e-02, 1.235991e-02, -3.554489e-03, 1.194961e-03, -2.050231e-04, 1.639984e-05, -5.009404e-07, 0.0),
    12: (-4.96528, -4.73802e-02, 1.36082e-02, -3.283982e-03, 5.351623e-04, -5.7665e-05, 3.593814e-06, -9.449184e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10162154B2/embodiment-7")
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
