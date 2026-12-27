"""US11360290B2/embodiment-2: telephoto lens, 3 elements, 3.5 mm, f/2.87. Optiland 0.7.1.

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
EPD = 3.5 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.213, None),  # 1: stop
    (0.835, 1.1, (1.536, 56.1)),
    (-191.902, 0.099, None),
    (2.233, 0.235, (1.641, 19.4)),
    (0.41, 0.728, None),  # 5
    (-70.929, 0.682, (1.535, 56)),
    (-0.824, 0.446, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.16115, 4.3466e-03, 1.2356e-02, 0.0),
    3: (-44.051, 1.1178e-01, -2.4026e-01, 0.0),
    4: (17.967, -2.3657e+00, 7.8056e-01, 0.0),
    5: (-0.95644, -1.6325e+00, 5.125e+00, -4.6191e+00),
    6: (-79.201, -7.9869e-02, -7.281e-02, -1.2957e+01),
    7: (-0.2103, 1.4107e-02, 1.0737e-02, -1.9248e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11360290B2/embodiment-2")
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
