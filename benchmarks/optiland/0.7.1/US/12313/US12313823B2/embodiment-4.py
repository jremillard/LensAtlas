"""US12313823B2/embodiment-4: wide-angle lens, 5 elements, 0.902 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 0.902 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -8.296, None),  # 1: stop
    (12.711, 1.0, (1.7175, 49.62)),
    (3.008, 2.352, None),
    (-4.704, 0.861, (1.544, 55.9)),
    (2.016, 2.463, None),  # 5
    (3.368, 1.656, (1.8887, 24.74)),
    (-6.648, 0.205, None),
    (4.166, 0.733, (1.6613, 76.27)),
    (0.636, 0.0, None),
    (0.636, 1.681, (1.544, 55.9)),  # 10
    (-2.166, 0.5, None),
    (INF, 0.4, (1.5233, 54.52)),
    (INF, 0.3, None),
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.531, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-90.0, 3.2182e-02, -8.1052e-03, 4.0479e-04, 2.3396e-04, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (0.3619, 1.5621e-01, -1.903e-01, 2.2794e-01, -1.8374e-01, 8.2815e-02, -1.8832e-02, 1.6342e-03),
    8: (-0.97521, -5.7188e-02, 4.9728e-02, -1.2366e-01, 1.8877e-01, -1.5125e-01, 5.7395e-02, -8.3677e-03),
    9: (-0.7489, -2.9034e-01, 6.9228e-02, 1.2308e-01, -6.8529e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    10: (-0.7489, -2.9034e-01, 6.9228e-02, 1.2308e-01, -6.8529e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    11: (-2.1875, 3.8298e-02, -1.0043e-01, 1.8856e-01, -1.8975e-01, 1.0371e-01, -2.8589e-02, 3.1232e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12313823B2/embodiment-4")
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
