"""US7957076B2/embodiment-1: camera lens, 2 elements, 2.53 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.53 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.11, None),  # 1: stop
    (0.8987, 0.704, (1.543, 56.5)),
    (1.44133, 0.715, None),
    (1.85616, 0.481, (1.543, 56.5)),
    (2.37015, 0.28, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.05, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.079, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-7.52636, 1.22824e+00, -2.81958e+00, 6.25942e+00, -6.20435e+00, 8.16578e-01),
    3: (-3.77899, 4.44061e-01, 5.82121e-01, -2.33373e+00, 2.07083e+01, -3.96052e+01),
    4: (-4.35047, -1.62067e-01, 2.07084e-01, -5.18754e-01, 3.82492e-01, -8.12593e-02),
    5: (-5.50963, -2.71647e-02, -3.513e-02, -1.04913e-01, 7.2717e-02, -1.85814e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7957076B2/embodiment-1")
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
