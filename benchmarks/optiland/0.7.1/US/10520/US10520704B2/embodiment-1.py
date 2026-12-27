"""US10520704B2/embodiment-1: miniature camera lens, 6 elements, 5.99 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.99 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.969, 1.2, (1.545, 56)),  # 1
    (2.274, 2.886, None),
    (-2.541, 1.202, (1.639, 23.5)),
    (-3.896, 0.1, None),
    (4.851, 1.105, (1.544, 55.9)),  # 5
    (25.641, 0.933, None),
    (INF, 1.534, None),  # 7: stop
    (10.609, 2.5, (1.534, 55.9)),
    (-14.055, 0.1, None),
    (6.297, 2.421, (1.534, 55.9)),  # 10
    (-3.95, 0.18, None),
    (-2.398, 0.838, (1.639, 23.5)),
    (-10.191, 2.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.005, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.8364, 2.9927e-03, -7.0072e-04, 4.3597e-05, -6.0258e-07),
    2: (-0.50899, -5.8766e-03, -9.9775e-04, -1.5542e-06, 1.7477e-06),
    3: (-3.9115, -3.6236e-03, -4.5836e-04, -1.0819e-05, 3.8876e-06),
    4: (-3.0389, 2.9924e-03, -7.179e-04, 9.5032e-05, -3.9643e-06),
    5: (-2.6795, -8.2108e-03, 1.1468e-03, -7.7113e-05, 5.0157e-06),
    6: (-99.0, -7.5672e-03, 7.5914e-04, -6.5812e-05, 6.0498e-06),
    8: (4.8854, 1.5738e-03, -4.3482e-04, 5.3516e-05, -2.5631e-06),
    9: (-29.736, -4.1239e-03, 5.2208e-04, 1.9173e-05, -2.9121e-06),
    10: (-4.9884, -3.791e-03, 1.7805e-04, 8.7013e-05, -8.208e-06),
    11: (-10.562, -1.1773e-02, 1.2706e-03, -6.059e-05, 3.9511e-07),
    12: (-5.188, 7.2514e-04, -7.652e-04, 8.8278e-05, -1.6677e-06),
    13: (-87.433, 1.5103e-02, -2.5644e-03, 2.3532e-04, -6.8159e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520704B2/embodiment-1")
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
