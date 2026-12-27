"""US9798105B2/embodiment-2: wide-angle lens, 4 elements, 2.12 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.12 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.052, 2.348, (1.535, 56.3)),  # 1
    (3.838, 1.836, None),
    (16.803, 2.4, (1.66, 20.4)),
    (7.162, 0.135, None),
    (INF, 0.069, None),  # 5: stop
    (1.615, 1.146, (1.53, 55.8)),
    (-1.338, 0.051, None),
    (13.791, 0.539, (1.634, 23.8)),
    (1.464, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.25, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.941, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.837, 2.6601e-03, -1.1199e-04, 2.3359e-06, -2.0557e-08),
    2: (-17.32, 6.692e-02, -1.1551e-02, 3.8673e-03, 0.0),
    3: (-1.0, -1.0518e-02, 3.5629e-03, -2.0226e-03, 1.6303e-04),
    4: (50.0, -1.2719e-01, 1.0308e-01, -8.5461e-02, 2.8326e-02),
    6: (-2.856, -7.6862e-02, 6.0234e-02, -7.2885e-02, 0.0),
    7: (-1.7534, 5.3164e-02, -1.5099e-01, 9.5127e-02, -3.8848e-02),
    8: (1.9139, -9.3741e-02, 8.1384e-03, -2.2526e-03, 9.8031e-03),
    9: (-6.3864, 1.3086e-02, 7.1834e-03, 3.2892e-03, -1.326e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798105B2/embodiment-2")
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
