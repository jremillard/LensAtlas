"""US11360290B2/embodiment-3: telephoto lens, 3 elements, 3.49 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.49 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.219, None),  # 1: stop
    (0.832, 1.1, (1.536, 56.1)),
    (12.122, 0.078, None),
    (1.826, 0.235, (1.634, 20.4)),
    (0.425, 0.803, None),  # 5
    (-8.118, 0.65, (1.634, 20.4)),
    (-0.94, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.14363, 1.6236e-03, 1.0931e-02, 0.0),
    3: (-99.0, -1.0885e-03, 2.5879e-01, -8.1284e+00),
    4: (11.524, -2.2956e+00, 2.3824e-01, -1.6394e+01),
    5: (-0.84375, -1.5125e+00, 3.2494e+00, 0.0),
    6: (-99.0, -5.9733e-02, 7.0589e-02, -9.4838e-03),
    7: (-0.23646, -5.0579e-03, 2.2086e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11360290B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
