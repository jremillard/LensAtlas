"""US11360290B2/embodiment-4: telephoto lens, 3 elements, 3.49 mm, f/2.91. Optiland 0.7.1.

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
    (INF, -0.198, None),  # 1: stop
    (0.98, 1.1, (1.641, 19.4)),
    (4.747, 0.049, None),
    (1.143, 0.249, (1.641, 19.4)),
    (0.418, 0.927, None),  # 5
    (-7.042, 0.646, (1.641, 19.4)),
    (-0.998, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.19305, 1.253e-02, 1.5918e-02, 0.0, 0.0),
    3: (-98.972, -4.0462e-02, -4.3006e-02, -6.5113e+00, 8.8257e+00),
    4: (4.1263, -1.6636e+00, -1.8618e+00, -9.1243e+00, -6.6654e+00),
    5: (-0.57793, -9.4061e-01, -1.4384e+00, 4.9643e+00, 0.0),
    6: (-99.0, -7.4709e-02, 1.4448e-01, 0.0, 0.0),
    7: (-0.10783, 8.3248e-03, 4.1756e-02, 2.4996e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11360290B2/embodiment-4")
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
