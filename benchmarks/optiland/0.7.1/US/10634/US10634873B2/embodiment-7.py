"""US10634873B2/embodiment-7: miniature camera lens, 4 elements, 1.84 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 1000.0
STOP = 3
EPD = 1.84 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.005, 0.374, (1.618, 22.5)),  # 1
    (1.344, 0.209, None),
    (INF, 0.163, None),  # 3: stop
    (-2.924, 0.689, (1.618, 22.5)),
    (-1.005, 0.229, None),  # 5
    (-0.34, 0.347, (1.618, 22.5)),
    (-0.73, 0.03, None),
    (0.778, 0.893, (1.618, 22.5)),
    (3.09, 0.5, None),
    (INF, 0.21, (1.508, 64.2)),  # 10
    (INF, 0.14, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.5963, 2.0767e-01, 1.8033e-01, 3.7078e-01, 0.0, 0.0, 0.0),
    2: (3.5943, -3.4294e-02, 1.6371e-01, -3.476e+00, 0.0, 0.0, 0.0),
    4: (-3.322, -5.8724e-01, -1.0831e+00, 8.881e-02, -3.563e+01, 0.0, 0.0),
    5: (0.036458, -9.8875e-02, -8.7868e-01, -2.4206e+00, 1.9241e+01, -3.5364e+01, 2.3156e+01),
    6: (-1.9412, 4.7519e-01, -9.5533e+00, 3.6391e+01, -5.8023e+01, 4.4998e+01, -1.4167e+01),
    7: (-0.99475, 2.888e-01, -2.0738e+00, 5.246e+00, -5.3727e+00, 2.0601e+00, 0.0),
    8: (-4.5839, -7.3312e-02, 9.1987e-02, -5.5296e-02, 1.1194e-02, -1.9353e-03, 0.0),
    9: (0.38486, -4.6224e-02, -1.4985e-01, 2.5475e-01, -1.9055e-01, 6.412e-02, -8.22e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10634873B2/embodiment-7")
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
