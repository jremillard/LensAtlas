"""US8760776B2/embodiment-4: miniature camera lens, 4 elements, 1.83 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.83 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (0.67556, 0.327, (1.544, 55.9)),
    (2.39215, 0.098, None),
    (-40.0, 0.2, (1.634, 23.8)),
    (2.42454, 0.157, None),  # 5
    (-2.06785, 0.394, (1.544, 55.9)),
    (-0.436344, 0.03, None),
    (100.0, 0.241, (1.544, 55.9)),
    (0.50164, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.265, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.195359, 1.74463e-01, -3.661e-01, 9.21362e+00, -3.49369e+01, 0.0, 0.0, 0.0),
    3: (1.0, -3.41721e-01, -5.34234e+00, 3.33862e+01, -1.90221e+02, 0.0, 0.0, 0.0),
    4: (1.0, -1.39292e+00, -4.02621e+00, -8.11548e+00, 1.85191e+02, -8.50386e+02, 0.0, 0.0),
    5: (26.2318, -5.36433e-01, -3.11531e+00, 9.04273e+00, 0.0, 0.0, 0.0, 0.0),
    6: (17.8303, 8.8075e-01, -1.94771e+00, 3.19953e+01, -3.52837e+02, 1.70484e+03, -4.09604e+03, 3.03122e+03),
    7: (-4.42633, -3.06712e-01, 2.01491e+00, 1.10894e+01, -3.08732e+01, -6.76515e+01, 2.62655e+02, -2.13684e+02),
    8: (-90.0, -7.00131e-01, 1.43114e+00, 2.13089e+00, -9.74126e+00, 1.27912e+01, -7.60949e+00, 1.7426e+00),
    9: (-8.48348, -8.63003e-01, 1.82291e+00, -2.97113e+00, 2.87938e+00, -1.33135e+00, 2.06728e-01, 6.53368e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8760776B2/embodiment-4")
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
