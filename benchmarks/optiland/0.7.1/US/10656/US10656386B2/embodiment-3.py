"""US10656386B2/embodiment-3: wide-angle lens, 6 elements, 3.07 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.07 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.784, 0.312, (1.545, 56)),  # 1
    (352.016, -0.03, None),
    (INF, 0.223, None),  # 3: stop
    (-5.163, 0.419, (1.544, 55.9)),
    (-2.689, -0.148, None),  # 5
    (INF, 0.198, None),
    (2.447, 0.255, (1.66, 20.4)),
    (1.825, 0.269, None),
    (-11.616, 0.3, (1.639, 23.5)),
    (4.714, 0.176, None),  # 10
    (3.663, 0.811, (1.544, 55.9)),
    (-0.784, 0.213, None),
    (-2.884, 0.35, (1.544, 55.9)),
    (0.993, 0.65, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.295, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.0264, -6.1488e-02, -5.3689e-02, -2.9959e-02, -8.9024e-02, 1.0338e-01, 0.0, 0.0),
    2: (90.0, -9.2151e-02, -1.1544e-01, 2.1625e-01, -3.0893e-01, 2.1201e-01, 0.0, 0.0),
    4: (-62.009, -2.0263e-02, -4.5953e-03, -6.112e-02, 1.9716e-01, -2.3824e-01, 0.0, 0.0),
    5: (-1.2672, -2.3732e-01, 3.4808e-01, -4.4297e-01, 2.0668e-01, -6.8185e-02, 0.0, 0.0),
    7: (-31.743, -1.6154e-01, -4.5578e-01, 8.35e-01, -7.2029e-01, 2.3571e-02, 2.2626e-01, 0.0),
    8: (-7.5462, 1.2278e-05, -3.9393e-01, 6.8269e-01, -5.5349e-01, 1.9083e-01, -2.2355e-02, 0.0),
    9: (18.09, -2.367e-01, 1.047e+00, -2.5281e+00, 3.6182e+00, -2.9626e+00, 1.2849e+00, -2.3079e-01),
    10: (2.9822, -6.0461e-01, 1.555e+00, -2.8053e+00, 3.0323e+00, -1.9799e+00, 7.2894e-01, -1.1401e-01),
    11: (-33.705, -3.5299e-01, 8.2541e-01, -1.0145e+00, 7.382e-01, -3.2523e-01, 7.8258e-02, -7.7332e-03),
    12: (-3.2481, -7.0069e-02, 2.6502e-02, 1.0619e-01, -9.7923e-02, 3.6557e-02, -6.5095e-03, 4.5521e-04),
    13: (-40.116, -7.3717e-02, 7.0775e-02, -1.2563e-01, 8.6242e-02, -2.6884e-02, 3.9936e-03, -2.3153e-04),
    14: (-7.2188, -3.9387e-02, -1.7549e-03, 2.8509e-03, -8.3115e-04, 1.3031e-04, -1.1605e-05, 4.5252e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656386B2/embodiment-3")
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
