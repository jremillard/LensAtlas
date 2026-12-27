"""US10025072B2/embodiment-5: wide-angle lens, 6 elements, 2.65 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.65 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.099, None),  # 1: stop
    (1.482, 0.373, (1.544, 55.9)),
    (3.921, 0.193, None),
    (212.307, 0.345, (1.544, 55.9)),
    (-4.046, -0.217, None),  # 5
    (INF, 0.349, None),
    (-5.24, 0.254, (1.66, 20.4)),
    (16.965, 0.154, None),
    (-1.798, 0.538, (1.544, 55.9)),
    (-0.674, 0.03, None),  # 10
    (-2.317, 0.305, (1.66, 20.4)),
    (-2.407, 0.03, None),
    (1.902, 0.42, (1.544, 55.9)),
    (0.635, 0.65, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.257, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.863, -6.8888e-02, -4.8205e-01, 4.3644e+00, -2.4683e+01, 6.1533e+01, -6.0214e+01, 0.0),
    3: (-67.965, 6.2564e-02, -7.7961e-01, 1.7363e+00, -6.9137e+00, 9.7064e+00, -8.3154e+00, 0.0),
    4: (-70.653, -2.5162e-01, 8.0584e-01, -1.2193e+01, 5.319e+01, -1.2672e+02, 1.1059e+02, 0.0),
    5: (-4.886, -2.0825e-01, -1.2789e+00, 3.6628e+00, -9.2547e+00, 9.5236e+00, -1.6768e+00, 0.0),
    7: (-77.491, -6.6501e-01, -2.0282e-01, 2.6971e-01, -4.0071e+00, 1.127e+01, -1.0482e+01, 3.2392e+00),
    8: (-19.663, -5.3579e-01, 5.0073e-01, -1.4266e+00, 2.4991e+00, -2.3536e+00, 1.2548e+00, -2.6066e-01),
    9: (-1.948, -4.7533e-01, 3.441e-01, -9.8454e-01, 3.2639e+00, -3.5255e+00, 1.5158e+00, -2.254e-01),
    10: (-2.0371, -4.0321e-01, 1.0898e+00, -3.4355e+00, 5.8448e+00, -4.634e+00, 1.7014e+00, -2.3103e-01),
    11: (-1.9306, 4.7267e-01, -5.4359e-01, 3.425e-01, -1.445e-01, 2.4296e-02, 2.3753e-03, -8.069e-04),
    12: (-89.996, 2.781e-01, -3.092e-01, 1.7834e-01, -7.1643e-02, 1.8822e-02, -2.7139e-03, 1.5529e-04),
    13: (-16.048, -1.2464e-01, 2.8187e-02, 1.083e-02, -6.7758e-03, 1.4366e-03, -1.414e-04, 5.3887e-06),
    14: (-5.0926, -1.533e-01, 8.6297e-02, -3.929e-02, 1.1894e-02, -2.124e-03, 1.9887e-04, -7.4637e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10025072B2/embodiment-5")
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
