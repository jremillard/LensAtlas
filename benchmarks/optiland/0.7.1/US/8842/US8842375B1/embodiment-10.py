"""US8842375B1/embodiment-10: miniature camera lens, 5 elements, 3.99 mm, f/2.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.99 / 2.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.187, None),  # 1: stop
    (1.483, 0.353, (1.544, 55.9)),
    (4.26, 0.295, None),
    (2.935, 0.2, (1.633, 23.4)),
    (1.845, 0.278, None),  # 5
    (-14.895, 0.444, (1.53, 55.8)),
    (-1.868, 0.298, None),
    (-1.045, 0.455, (1.633, 23.4)),
    (-1.693, 0.164, None),
    (1.621, 0.8, (1.535, 55.7)),  # 10
    (1.456, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.716, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.7811, 1.2651e-01, -9.7804e-04, 7.9437e-02, -1.4948e-01, 2.3221e-01, -1.2312e-01, 0.0),
    3: (-5.1688, -1.7264e-02, 3.0386e-02, 4.4658e-02, -2.4022e-01, 3.988e-01, -2.8924e-01, 0.0),
    4: (-30.0, -1.4024e-01, -1.0495e-01, 1.3207e-02, 2.476e-01, -5.5114e-01, 2.3396e-01, 0.0),
    5: (2.458, -2.9491e-01, 1.342e-01, -2.8075e-01, 4.5301e-01, -5.3215e-01, 1.8587e-01, 0.0),
    6: (-1.0, -5.108e-02, -8.1513e-02, 2.3147e-01, -1.3609e-01, 6.0525e-02, -6.1159e-02, 0.0),
    7: (-3.5848, -4.2851e-02, -2.3292e-01, 4.7681e-01, -2.0759e-01, -2.196e-03, 9.7445e-03, 0.0),
    8: (-3.1576, 1.278e-01, -6.8325e-01, 1.46e+00, -1.3191e+00, 5.7075e-01, -9.9386e-02, 0.0),
    9: (-9.2635, -2.6651e-01, 2.6078e-01, -1.3915e-01, 8.833e-02, -3.6286e-02, 5.426e-03, 0.0),
    10: (-1.3087, -4.2721e-01, 2.8283e-01, -1.5026e-01, 5.21e-02, -9.1456e-03, 5.6385e-04, 1.0068e-05),
    11: (-0.65742, -2.6096e-01, 1.1632e-01, -4.4594e-02, 1.1134e-02, -1.7406e-03, 1.5193e-04, -5.8802e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842375B1/embodiment-10")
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
