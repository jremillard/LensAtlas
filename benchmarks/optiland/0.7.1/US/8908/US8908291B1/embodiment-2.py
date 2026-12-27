"""US8908291B1/embodiment-2: wide-angle lens, 4 elements, 2.2 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.2 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04, None),  # 1: stop
    (1.82, 0.46, (1.544, 56)),
    (-5.71, 0.2, None),
    (-14.68, 0.25, (1.642, 22)),
    (3.44, 0.19, None),  # 5
    (-2.56, 0.62, (1.544, 56)),
    (-0.62, 0.14, None),
    (1.03, 0.25, (1.544, 56)),
    (0.45, 0.39, None),
    (INF, 0.21, (1.517, 64)),  # 10
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-18.5989, 2.501e-01, -1.3873e+00, 2.139e+00, 5.771e+00, -7.46549e+01, 1.607376e+02),
    3: (69.62838, -5.407e-01, 1.642e-01, -1.2215e+00, 4.835e-01, 1.26344e+01, -1.67486e+01),
    4: (94.17092, -9.99e-01, 1.1533e+00, -7.348e+00, 3.27357e+01, -4.2812e+01, 1.34077e+01),
    5: (-100.0, -2.466e-01, 3.45e-02, 7.284e-01, -1.3466e+00, 2.3236e+00, -1.5321e+00),
    6: (0.4093, 4.5e-03, 3.576e-01, -4.797e-01, -6.88e-02, 3.859e-01, -1.639e-01),
    7: (-1.857, 8.23e-02, -3.626e-01, 3.08e-01, 5.311e-01, -6.83e-01, 2.257e-01),
    8: (-18.881, -1.255e-01, -1.81e-02, 4.27e-02, -8.1e-03, -1.3e-03, 3e-04),
    9: (-4.0749, -1.772e-01, 1.039e-01, -4.69e-02, 1.08e-02, -7e-04, -1e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908291B1/embodiment-2")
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
