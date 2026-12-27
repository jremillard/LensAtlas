"""US11194126B2/embodiment-8: wide-angle lens, 5 elements, 0.74 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.74 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.995, 0.507, (1.641, 19.5)),  # 1
    (0.606, 1.206, None),
    (4.583, 1.446, (1.641, 19.5)),
    (-3.676, 0.068, None),
    (INF, 0.02, None),  # 5: stop
    (2.498, 0.716, (1.567, 28.2)),
    (-0.716, 0.021, None),
    (-1.331, 0.421, (1.641, 19.5)),
    (0.961, 0.099, None),
    (1.873, 0.739, (1.535, 56)),  # 10
    (-0.92, 1.188, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.0419, -7.0793e-04, 4.0931e-04, -4.4892e-05, 2.3976e-05, 0.0, 0.0, 0.0),
    2: (-1.8729, 5.2447e-01, -3.5985e-01, 2.7573e-01, -1.0468e-01, 0.0, 0.0, 0.0),
    3: (20.463, -1.4968e-01, -9.2746e-02, -7.5139e-02, 2.6124e-02, 0.0, 0.0, 0.0),
    4: (-70.053, -7.2665e-01, 1.1324e+00, 6.9249e-02, -1.8511e+00, 4.7892e-03, 0.0, 0.0),
    6: (-7.3994, -4.9888e-01, 1.1182e+00, -4.7676e-01, -7.0356e+00, 1.6406e+01, -1.6718e+01, 0.0),
    7: (-0.68229, 7.737e-01, -3.3035e+00, 1.2496e+01, -3.5353e+01, 4.5285e+01, -2.2837e+01, 0.0),
    8: (2.1175, -4.5533e-01, 7.8637e-02, 2.047e+00, -1.9677e+00, -2.1298e+01, 2.8679e+01, -3.8229e-01),
    9: (-7.2034, -5.9351e-01, 1.1314e+00, -2.9623e+00, 4.4137e+00, -4.0322e+00, 1.9848e+00, 0.0),
    10: (1.978, -2.1266e-01, 1.1499e-01, -6.9089e-01, 9.6324e-01, -7.9438e-01, 2.7962e-01, -3.6881e-02),
    11: (-1.0023, 2.0321e-01, -4.113e-02, 6.6517e-01, -1.315e+00, 1.0597e+00, -4.1166e-01, 6.3205e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194126B2/embodiment-8")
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
