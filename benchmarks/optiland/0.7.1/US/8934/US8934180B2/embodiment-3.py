"""US8934180B2/embodiment-3: miniature camera lens, 5 elements, 1.91 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.91 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.042, None),  # 1: stop
    (1.311, 0.343, (1.544, 55.9)),
    (-8.36, 0.079, None),
    (-3.391, 0.309, (1.544, 55.9)),
    (-1.489, 0.181, None),  # 5
    (-0.631, 0.22, (1.64, 23.3)),
    (-1.166, 0.03, None),
    (-1.945, 0.268, (1.544, 55.9)),
    (-1.106, 0.06, None),
    (0.626, 0.32, (1.544, 55.9)),  # 10
    (0.487, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.1704, 1.4799e-01, -2.1188e+00, 6.7956e+00, -2.9551e+01, 5.3864e+00, -3.2247e+01, 0.0),
    3: (-1.0, -8.5052e-01, -1.5278e+00, -7.4692e-01, 3.9841e+00, -4.6624e+01, 6.0611e+01, 0.0),
    4: (-1.0181, -8.8327e-01, 6.8418e-01, -2.8337e+01, 1.8399e+02, -5.5176e+02, 6.7767e+02, 0.0),
    5: (-27.625, -1.504e+00, 1.0712e+00, -3.4472e+00, 1.2209e+01, 2.9534e+00, -1.3722e+01, 0.0),
    6: (-1.1527, -2.0581e+00, 5.4641e+00, -2.9603e+00, 3.4737e+01, -1.1626e+02, 1.0991e+02, 0.0),
    7: (-2.8007, -1.3338e+00, 3.2707e+00, -6.1232e-01, -2.0662e+00, 4.4972e+00, -3.5919e+00, 0.0),
    8: (-27.254, 2.5162e+00, -1.1448e+01, 3.4601e+01, -7.3631e+01, 8.8531e+01, -4.4757e+01, 0.0),
    9: (-1.2199, 2.4586e+00, -4.4087e+00, 2.3846e+00, 2.0821e+00, -3.6491e+00, 1.8248e+00, -3.0814e-01),
    10: (-1.6392, -1.3523e+00, 2.8451e+00, -4.1899e+00, 3.7297e+00, -1.916e+00, 5.2744e-01, -6.0354e-02),
    11: (-3.5223, -4.7562e-01, 8.1006e-01, -1.0575e+00, 7.9821e-01, -3.4353e-01, 7.7835e-02, -7.0205e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8934180B2/embodiment-3")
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
