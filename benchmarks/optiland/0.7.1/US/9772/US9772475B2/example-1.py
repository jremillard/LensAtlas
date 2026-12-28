"""US9772475B2/example-1: miniature camera lens, 7 elements, 6.37 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 6.37 / 2.1
HALF_FIELD = 36.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.938, 0.664, (1.5346, 56.1)),  # 1
    (-39.287, 0.043, None),  # 2: stop
    (-20.392, 0.249, (1.6355, 23.9)),
    (27.375, 0.03, None),
    (12.783, 0.454, (1.5346, 56.1)),  # 5
    (87.942, 1.321, None),
    (-2.706, 0.29, (1.6355, 23.9)),
    (-4.241, 0.039, None),
    (5.324, 0.804, (1.5346, 56.1)),
    (8.893, 0.458, None),  # 10
    (3.023, 0.87, (1.5346, 56.1)),
    (6.139, 0.948, None),
    (3.899, 0.846, (1.5346, 56.1)),
    (1.926, 0.5, None),
    (INF, 0.21, (1.5168, 64.2)),  # 15
    (INF, 0.56, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -9.524e-03, -3.649e-03, -1.721e-04, 5.316e-05, -1.331e-05, -5.864e-06, 1.745e-06),
    2: (0.0, 1.733e-02, -4.592e-02, 2.795e-02, -8.522e-03, 1.216e-03, -6.72e-05, 3.155e-06),
    3: (0.0, 5.529e-02, -6.343e-02, 3.238e-02, -8.938e-03, 1.114e-03, 8.147e-06, -9.325e-06),
    4: (0.0, 5.1e-02, -4.564e-02, 1.684e-02, -3.284e-03, 3.997e-05, 1.961e-04, -3.99e-05),
    5: (0.0, 1.637e-02, -1.257e-02, 7.554e-03, -9.676e-04, -1.287e-05, -2.479e-05, 5.859e-06),
    6: (0.0, -8.571e-03, 2.437e-03, 3.153e-03, -9.565e-04, 5.912e-06, 1.579e-05, -1.306e-06),
    7: (0.0, -1.729e-02, 4.024e-03, 2.953e-03, -8.843e-04, -7.623e-05, 1.622e-05, 4.166e-08),
    8: (0.0, -2.763e-02, 8.731e-03, -4.653e-04, 3.822e-04, -1.862e-04, 7.797e-06, 3.073e-06),
    9: (0.0, -1.238e-02, 5.084e-04, -2.256e-05, -3.302e-06, -9.424e-06, 1.855e-06, -3.141e-07),
    10: (0.0, -1.407e-02, -1.314e-03, 1.46e-04, 1.88e-07, 4.684e-07, -6.436e-07, -1.461e-08),
    11: (0.0, -1.483e-02, -1.411e-03, -6.919e-06, -1.842e-05, 4.691e-07, 3.865e-07, -3.283e-08),
    12: (0.0, 7.722e-03, -3.831e-03, 3.406e-04, -7.814e-06, -2.073e-07, -1.517e-08, 1.388e-09),
    13: (0.0, -6.169e-02, 5.589e-03, -1.484e-04, -2.147e-06, -8.704e-08, 1.393e-08, -4.18e-10),
    14: (-3.763, -2.616e-02, 3.3e-03, -2.298e-04, 6.135e-06, 1.552e-07, -1.233e-08, 2.098e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9772475B2/example-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
