"""US12313823B2/embodiment-2: wide-angle lens, 5 elements, 0.916 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 0.916 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -7.432, None),  # 1: stop
    (9.402, 1.0, (1.8557, 41.94)),
    (2.799, 2.06, None),
    (-10.92, 0.7, (1.544, 55.9)),
    (1.213, 1.5, None),  # 5
    (2.526, 2.01, (1.7913, 24.6)),
    (-35.06, 0.06, None),
    (1.958, 0.7, (1.6613, 76.27)),
    (0.771, 0.0, None),
    (0.771, 1.417, (1.544, 55.9)),  # 10
    (-2.307, 0.5, None),
    (INF, 0.4, (1.5233, 54.52)),
    (INF, 0.3, None),
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.404, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-5.3385, 2.5335e-02, -7.0095e-03, 3.2252e-04, 2.363e-04, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (-4.4212, 2.9664e-01, -2.4729e-01, 2.4551e-01, -1.8543e-01, 8.2815e-02, -1.8832e-02, 1.6342e-03),
    8: (-1.0122, -1.3115e-02, 3.5738e-02, -1.3924e-01, 2.0801e-01, -1.5125e-01, 5.7395e-02, -8.3677e-03),
    9: (-0.69839, 1.1546e-01, -3.2478e-01, 5.9919e-01, -8.9274e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    10: (-0.69839, 1.1546e-01, -3.2478e-01, 5.9919e-01, -8.9274e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    11: (-1.9614, 4.8855e-02, -5.0578e-02, 1.5968e-01, -1.8588e-01, 1.0371e-01, -2.8589e-02, 3.1232e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12313823B2/embodiment-2")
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
