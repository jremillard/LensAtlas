"""US11940597B2/embodiment-3: telephoto lens, 4 elements, 13.54 mm, f/3.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 13.54 / 3.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.466, None),  # 1
    (3.352, 2.5, (1.534, 56)),
    (100.0, 0.15, None),
    (-19.324, 0.952, (1.669, 19.5)),
    (9.135, 0.162, None),  # 5
    (INF, 1.348, None),  # 6: stop
    (9.172, 1.0, (1.704, 14)),
    (100.0, 0.054, None),
    (INF, 0.119, None),
    (-11.885, 1.043, (1.639, 23.3)),  # 10
    (9.842, 1.5, None),
    (INF, 2.8, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.113, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.074671, -2.1079e-04, 3.2173e-06, 2.8121e-06, -6.859e-06, 2.6795e-06, -3.4309e-07, 0.0),
    3: (0.0, 9.2412e-03, -3.4865e-03, 1.3122e-03, 9.4108e-04, -1.5055e-03, 8.3135e-04, -1.7677e-04),
    4: (0.0, 7.008e-03, -5.8614e-03, 5.9631e-03, -4.2249e-03, 1.9194e-03, -3.8499e-04, -2.9186e-06),
    5: (-3.215, -6.7604e-04, -3.0851e-03, 5.8295e-03, -5.4802e-03, 2.9898e-03, -6.8007e-04, -6.5703e-06),
    7: (0.0, -8.0245e-03, -3.5856e-03, 5.0568e-03, -7.9177e-03, 9.9165e-03, -6.4463e-03, 1.5965e-03),
    8: (0.0, -5.4629e-03, -3.0597e-02, 6.2123e-02, -9.2284e-02, 9.2755e-02, -5.083e-02, 1.1227e-02),
    10: (0.0, -1.5498e-02, -3.1572e-02, 6.5914e-02, -9.5345e-02, 9.3974e-02, -5.1043e-02, 1.1235e-02),
    11: (0.0, -1.2332e-02, -6.8675e-04, 2.8672e-03, -2.1179e-03, 1.0625e-03, -4.0833e-04, 7.9216e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11940597B2/embodiment-3")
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
