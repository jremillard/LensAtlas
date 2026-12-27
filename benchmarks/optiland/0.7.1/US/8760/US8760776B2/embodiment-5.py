"""US8760776B2/embodiment-5: miniature camera lens, 4 elements, 1.83 mm, f/2.45. Optiland 0.7.1.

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
    (INF, -0.084, None),  # 1: stop
    (0.73989, 0.337, (1.544, 55.9)),
    (2.93534, 0.101, None),
    (9.7835, 0.2, (1.634, 23.8)),
    (1.82068, 0.163, None),  # 5
    (-1.98192, 0.38, (1.544, 55.9)),
    (-0.38305, 0.046, None),
    (-89.2857, 0.2, (1.544, 55.9)),
    (0.44603, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.511975, 1.60088e-01, -1.54921e+00, 1.54961e+01, -7.99874e+01, 0.0, 0.0, 0.0),
    3: (-65.5708, -7.44096e-01, -4.54269e+00, -5.06354e-01, -7.25005e+00, 0.0, 0.0, 0.0),
    4: (-90.0, -2.07804e+00, -3.28396e+00, -2.1955e+01, 2.92651e+02, -5.50671e+02, 0.0, 0.0),
    5: (10.757, -8.82212e-01, -2.47658e+00, 1.21935e+01, 0.0, 0.0, 0.0, 0.0),
    6: (14.9162, 7.0245e-01, 1.0235e+00, 2.74174e+01, -3.72519e+02, 1.77589e+03, -3.87694e+03, 2.8214e+03),
    7: (-4.0287, -5.96867e-01, 2.93136e+00, 1.40309e+01, -4.96786e+01, -2.3953e+01, 2.00729e+02, -1.72774e+02),
    8: (-90.0, -7.45617e-01, 2.44634e+00, -4.27448e+00, 6.21852e+00, -7.00715e+00, 4.72589e+00, -1.3508e+00),
    9: (-7.98775, -1.02207e+00, 2.87904e+00, -6.60847e+00, 1.01685e+01, -9.97783e+00, 5.65782e+00, -1.37835e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8760776B2/embodiment-5")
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
