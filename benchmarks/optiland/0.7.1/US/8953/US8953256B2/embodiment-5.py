"""US8953256B2/embodiment-5: miniature camera lens, 5 elements, 4.111 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.111 / 2.25
HALF_FIELD = 34.34

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.812, 0.624, (1.5346, 56.16)),  # 1
    (-4.538, 0.088, None),  # 2: stop
    (-2.083, 0.28, (1.6355, 23.91)),
    (-320.118, 0.096, None),
    (1.393, 0.28, (1.6355, 23.91)),  # 5
    (1.614, 0.698, None),
    (-2.464, 0.726, (1.5346, 56.16)),
    (-0.976, 0.065, None),
    (-11.549, 0.646, (1.5094, 55.87)),
    (1.389, 0.3, None),  # 10
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.858, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.018, -6.038e-02, 2.494e-02, -1.527e-01, 1.676e-01, -1.602e-01, 4.644e-02, 6.744e-03),
    2: (0.0, 2.219e-02, -7.983e-02, 5.781e-02, -6.438e-02, 2.955e-02, 3.578e-02, -3.084e-02),
    3: (0.0, 3.008e-01, -3.511e-01, 3.149e-01, 7.352e-02, -4.531e-01, 4.787e-01, -1.812e-01),
    4: (0.0, -8.64e-03, 7.081e-03, 1.515e-02, -1.81e-02, 7.286e-02, -4.953e-02, -5.871e-03),
    5: (0.0, -3.056e-01, 1.194e-01, -3.386e-01, 4.971e-01, -2.594e-01, 2.912e-02, -2.117e-03),
    6: (0.0, -8.524e-03, -2.634e-01, 2.261e-01, 2.489e-02, -9.557e-02, 3.88e-02, -5.605e-03),
    7: (0.0, 2.074e-02, 4.216e-03, -3.103e-02, 1.38e-01, -1.817e-01, 1.071e-01, -2.654e-02),
    8: (-0.6298, 2.653e-01, -1.895e-01, 1.494e-01, -3.43e-02, 5.378e-04, -2.241e-03, 9.631e-04),
    9: (0.0, -5.732e-02, 9.599e-03, 1.921e-02, -1.112e-02, 2.508e-03, -2.327e-04, 2.567e-06),
    10: (-9.238, -8.861e-02, 4.786e-02, -2.237e-02, 7.196e-03, -1.491e-03, 1.762e-04, -9.029e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8953256B2/embodiment-5")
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
