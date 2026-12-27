"""US8724238B2/embodiment-6: miniature camera lens, 5 elements, 3.66 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.074, None),  # 1: stop
    (1.434, 0.7, (1.544, 55.9)),
    (-2.899, 0.191, None),
    (-1.168, 0.336, (1.64, 23.3)),
    (-3.199, 0.13, None),  # 5
    (30.832, 0.307, (1.64, 23.3)),
    (-3.879, 0.567, None),
    (-0.848, 0.25, (1.535, 56.3)),
    (-1.017, 0.119, None),
    (-2.598, 0.401, (1.535, 56.3)),  # 10
    (-76.923, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.299, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.16607, -7.8667e-02, -2.0583e-02, -2.34e-01, -5.3332e-02, -4.6832e-01, 0.0, 0.0),
    3: (-1.0, -2.0498e-01, -2.0681e-01, 5.2579e-01, -7.3948e-01, 2.5558e-01, 0.0, 0.0),
    4: (-2.5055, -1.545e-02, 3.5932e-01, -1.5751e-01, -6.5872e-02, 2.1916e-01, 0.0, 0.0),
    5: (-1.1967, -2.632e-02, 2.4387e-01, -1.2688e-01, -7.083e-02, -1.2738e-01, 0.0, 0.0),
    6: (-1.0, -2.7136e-01, -2.0256e-01, -2.8335e-01, 3.1464e-01, -1.3658e-01, 7.6515e-02, 1.6716e-02),
    7: (-20.0, 1.7616e-02, -2.4114e-01, 2.3706e-02, 6.2611e-02, 3.0695e-01, 0.0, 0.0),
    8: (-1.0492, 1.9364e-01, -1.9546e-01, 1.4029e-02, -1.26e-01, 2.6382e-02, 0.0, 0.0),
    9: (-0.59107, 1.5515e-01, -9.1431e-03, 7.3727e-03, -8.4151e-03, 6.5391e-04, 0.0, 0.0),
    10: (1.0254, -1.3204e-01, 4.3753e-02, -2.9693e-03, -6.1132e-05, 1.6225e-03, 0.0, 0.0),
    11: (-1.0, -7.3365e-02, -1.8557e-02, 1.3225e-02, -5.9566e-03, 6.9961e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724238B2/embodiment-6")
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
