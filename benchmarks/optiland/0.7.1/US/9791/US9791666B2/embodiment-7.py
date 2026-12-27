"""US9791666B2/embodiment-7: miniature camera lens, 4 elements, 3.45 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.45 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.287, None),  # 1: stop
    (1.149, 0.619, (1.542, 62.9)),
    (-5.397, 0.05, None),
    (4.467, 0.35, (1.844, 24.8)),
    (1.386, 0.804, None),  # 5
    (-6.731, 0.717, (1.81, 40.9)),
    (-1.77, 0.202, None),
    (-0.923, 0.35, (1.518, 63.5)),
    (-4.355, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.119, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.2791, 1.638e-01, 5.6593e-03, -2.046e-01, 3.4207e-01, -2.0685e-01, -2.0054e-01),
    3: (12.495, 2.8711e-03, 1.8196e-01, -6.9411e-01, 1.0676e+00, -1.0943e+00, 4.3787e-01),
    4: (-35.914, -6.3327e-02, 2.7723e-01, -4.7083e-01, 3.435e-01, 3.2944e-01, -3.3347e-01),
    5: (-0.48833, -6.5232e-02, 1.3203e-01, 1.77e+00, -8.528e+00, 2.0221e+01, -1.6229e+01),
    6: (-11.202, -1.4191e-01, -1.5151e-01, -1.3307e-01, 7.0483e-01, -2.0154e+00, 1.6506e+00),
    7: (-12.423, -1.8106e-01, 5.8948e-01, -2.6832e+00, 5.5491e+00, -5.3893e+00, 2.0265e+00),
    8: (-0.22386, 8.2051e-01, -8.4785e-01, -2.0183e+00, 7.6457e+00, -8.4344e+00, 3.2815e+00),
    9: (5.8622, 4.1503e-01, -1.0656e+00, 1.1148e+00, -6.0109e-01, 1.3333e-01, -4.6614e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791666B2/embodiment-7")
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
