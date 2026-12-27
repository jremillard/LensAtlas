"""US12541079B2/embodiment-5: miniature camera lens, 3 elements, 1.13 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.13 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.005, None),  # 1: stop
    (1.2542, 0.429, (1.634, 20.4)),
    (-1.4775, 0.261, None),
    (-0.3032, 0.22, (1.634, 20.4)),
    (-0.3837, 0.035, None),  # 5
    (1.343, 0.485, (1.634, 20.4)),
    (1.7397, 0.047, None),
    (INF, 0.15, (1.508, 64.2)),
    (INF, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.3147, -4.5984355e-01, -2.0764716e+00, 3.0191641e+00, -1.4969229e+01, -3.7702398e+02, 8.7561475e+02, 0.0),
    3: (0.270491, -8.261682e-01, -1.4125353e+00, -2.5613596e+00, 1.849635e+01, -3.7273536e+01, 3.8382176e+00, 0.0),
    4: (-1.0, 8.2337943e-01, 3.5884952e+01, -4.2864011e+02, 2.7803678e+03, -1.0172553e+04, 1.9932183e+04, -1.6226012e+04),
    5: (-1.0, 1.4123476e+00, 1.0055916e+01, -1.0944189e+02, 5.6828497e+02, -1.6242918e+03, 2.3557555e+03, -1.2932304e+03),
    6: (-0.187777, -1.7004994e-01, 1.0890507e-01, -2.7796231e+01, 1.0607285e+02, -5.5807917e+01, -6.7605637e+02, 9.5247563e+02),
    7: (-3.26301, -1.8284658e+00, 1.164257e+01, -5.8554631e+01, 1.5960312e+02, -2.5176559e+02, 2.0841742e+02, -6.3524748e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541079B2/embodiment-5")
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
