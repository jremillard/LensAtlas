"""US11360290B2/embodiment-1: telephoto lens, 3 elements, 3.5 mm, f/2.87. Optiland 0.7.1.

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
    (INF, -0.221, None),  # 1: stop
    (0.815, 1.1, (1.536, 56.1)),
    (2.518, 0.123, None),
    (1.726, 0.244, (1.641, 19.4)),
    (0.433, 0.776, None),  # 5
    (230.881, 0.518, (1.535, 56)),
    (-0.805, 0.529, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.16101, 1.0747e-03, 8.8577e-03, 0.0),
    3: (-0.68815, -5.0294e-01, 1.4628e+00, -9.8129e+00),
    4: (1.0396, -3.1909e+00, 2.0252e+00, -1.3298e+01),
    5: (-1.1134, -1.895e+00, 7.1493e+00, 0.0),
    6: (90.0, -6.0769e-02, -8.7992e-02, -3.6556e-03),
    7: (-0.15422, 3.332e-02, 1.4314e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11360290B2/embodiment-1")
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
