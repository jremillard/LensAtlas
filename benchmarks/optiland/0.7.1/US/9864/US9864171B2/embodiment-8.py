"""US9864171B2/embodiment-8: miniature camera lens, 5 elements, 5.04 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.04 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.377, None),  # 1: stop
    (1.229, 0.574, (1.544, 55.9)),
    (33.442, 0.098, None),
    (4.061, 0.25, (1.639, 23.5)),
    (1.356, 0.319, None),  # 5
    (4.347, 0.25, (1.639, 23.5)),
    (4.763, 1.21, None),
    (-8.648, 0.3, (1.544, 55.9)),
    (4.435, 0.123, None),
    (11.338, 0.575, (1.639, 23.5)),  # 10
    (-54.039, 0.244, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.043351, 9.3752e-03, -1.111e-02, 1.2668e-02, -4.8302e-03, 0.0, 0.0, 0.0),
    3: (-1.0, 2.8757e-02, -1.284e-02, 8.4014e-02, -7.1525e-02, 0.0, 0.0, 0.0),
    4: (-1.0, -1.9691e-01, 3.4551e-01, -8.1231e-02, -1.0206e-01, 0.0, 0.0, 0.0),
    5: (1.1847, -3.4324e-01, 5.8295e-01, -3.2692e-01, 3.8781e-01, 0.0, 0.0, 0.0),
    6: (9.0055, -5.8596e-02, 1.4156e-01, 2.2314e-01, -2.1913e-01, 0.0, 0.0, 0.0),
    7: (-1.0, 9.0187e-02, 2.5772e-02, 4.5101e-01, -5.2796e-01, 1.3228e-01, 0.0, 0.0),
    8: (-1.0, -5.3935e-02, -1.3216e-01, 1.9727e-01, -1.3633e-01, 5.7659e-02, -1.3499e-02, 1.3083e-03),
    9: (-1.0, 8.2366e-03, -9.9224e-02, 5.2752e-02, -1.8475e-02, 8.215e-03, -2.8456e-03, 3.7615e-04),
    10: (-26.605, -3.2572e-02, 1.0214e-01, -1.9597e-01, 1.4279e-01, -5.1307e-02, 9.1047e-03, -6.3354e-04),
    11: (-72.579, -9.3396e-02, 9.1349e-02, -9.5207e-02, 5.3534e-02, -1.6498e-02, 2.6502e-03, -1.7113e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-8")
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
