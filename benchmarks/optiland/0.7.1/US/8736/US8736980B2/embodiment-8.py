"""US8736980B2/embodiment-8: wide-angle lens, 5 elements, 1.58 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.58 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-16.792, 0.696, (1.634, 23.8)),  # 1
    (-52.92, 0.285, None),
    (5.752, 0.23, (1.535, 56.3)),
    (8.312, 0.025, None),
    (INF, 0.126, None),  # 5: stop
    (4.435, 0.632, (1.544, 55.9)),
    (-0.651, 0.239, None),
    (-0.315, 0.23, (1.64, 23.3)),
    (-0.943, 0.03, None),
    (0.491, 0.566, (1.544, 55.9)),  # 10
    (1.019, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.0, 9.5937e-02, -3.856e-02, 7.6108e-03, 9.1143e-03, -6.141e-03, 1.4205e-03, 0.0),
    2: (2.0, 1.4372e-01, -9.4035e-02, -2.7431e-01, 1.2968e+00, -1.8324e+00, 1.0217e+00, 0.0),
    3: (-4.4304, -6.8322e-01, -1.2702e+00, 1.6055e+01, -4.7069e+01, 3.5927e+01, 8.6277e-07, 0.0),
    4: (-20.0, -1.0959e+00, -1.5497e+00, 5.1514e+01, -2.5877e+02, 3.7781e+01, 4.2245e-08, 0.0),
    6: (-20.0, -1.0362e+00, 1.2222e+00, -3.8235e+01, 2.5494e+02, -6.365e+02, 8.1414e+02, 0.0),
    7: (-6.5225, -2.8509e+00, 8.1861e+00, -2.2148e+01, 3.3829e+01, -3.8392e+01, 4.159e+01, 0.0),
    8: (-3.555, -3.258e+00, 1.9331e+01, -5.7054e+01, 9.6575e+01, -7.7877e+01, 1.3346e+01, 0.0),
    9: (-0.19704, -7.4863e-01, 6.8557e+00, -1.5888e+01, 2.0758e+01, -1.4786e+01, 4.4427e+00, 1.6734e-02),
    10: (-6.7304, 1.551e-02, -4.6332e-01, 7.9262e-01, -8.0469e-01, 4.7195e-01, -1.4145e-01, 0.0),
    11: (-0.78078, -3.0062e-01, -2.0409e-01, 5.8901e-01, -6.0781e-01, 3.2686e-01, -9.1907e-02, 1.0603e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736980B2/embodiment-8")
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
