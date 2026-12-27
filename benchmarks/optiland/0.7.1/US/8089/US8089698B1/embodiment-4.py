"""US8089698B1/embodiment-4: wide-angle lens, 4 elements, 0.69 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.69 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.8909, 1.3, (1.53, 55.8)),  # 1
    (0.70062, 2.156, None),
    (3.0065, 1.476, (1.634, 23.8)),
    (-10.1667, 0.716, None),
    (INF, 0.159, None),  # 5: stop
    (3.2961, 0.88, (1.514, 56.8)),
    (128.437, 0.118, None),
    (2.96919, 1.194, (1.514, 56.8)),
    (-1.13496, 0.401, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.406, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.84791, -1.61005e-03, 1.8523e-05, 3.25524e-07, -5.76104e-09),
    2: (-0.917395, -4.03922e-02, -2.4645e-03, 1.73357e-03, -5.66766e-04),
    3: (-0.359662, -4.74113e-03, 4.43449e-03, -3.04741e-04, -1.35792e-05),
    4: (-1.0, 2.13909e-02, -1.9399e-03, -2.68589e-04, 2.12823e-04),
    6: (1.68094, -2.66969e-03, 1.14775e-02, -1.07163e-02, 2.85559e-03),
    7: (-1.0, -8.16151e-02, -6.57381e-02, 7.46727e-02, -1.88749e-02),
    8: (-1.0, -1.49597e-01, 6.62732e-02, -1.27487e-01, 3.89862e-02),
    9: (-0.57781, 1.9837e-01, -2.94581e-02, -3.09593e-02, 1.0684e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8089698B1/embodiment-4")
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
