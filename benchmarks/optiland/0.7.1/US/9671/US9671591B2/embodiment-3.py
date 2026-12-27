"""US9671591B2/embodiment-3: miniature camera lens, 7 elements, 4.64 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.64 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.183, None),  # 1: stop
    (2.968, 0.434, (1.514, 56.8)),
    (3.023, 0.076, None),
    (7.126, 0.275, (1.544, 55.9)),
    (67.767, 0.05, None),  # 5
    (2.287, 0.442, (1.544, 55.9)),
    (2.209, 0.166, None),
    (6.388, 0.565, (1.544, 55.9)),
    (-3.03, 0.05, None),
    (-4.074, 0.476, (1.639, 23.5)),  # 10
    (9.481, 0.334, None),
    (-34.556, 1.234, (1.53, 55.8)),
    (-1.553, 0.562, None),
    (-25.506, 0.6, (1.514, 56.8)),
    (1.484, 0.84, None),  # 15
    (INF, 0.3, (1.519, 64.2)),
    (INF, 0.197, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.9875, -2.1311e-02, 3.0511e-02, -2.0597e-02, -8.7742e-03, 1.605e-02, -5.5323e-03),
    3: (-18.419, -1.0748e-01, 4.6144e-02, -1.3045e-02, -2.7408e-03, 1.6226e-02, -8.0878e-03),
    4: (0.0, -1.3486e-01, 9.76e-02, -3.3164e-02, 2.2853e-03, 1.068e-02, -5.4479e-03),
    5: (-1.0, -6.9456e-03, 2.5899e-02, -2.4166e-02, 8.1611e-03, -2.3576e-03, 5.2035e-04),
    6: (-3.2732, -1.9888e-02, -1.6587e-02, -3.8105e-03, -1.341e-04, 0.0, 0.0),
    7: (-1.4055, -5.0154e-02, 7.4581e-03, -1.0094e-02, -6.9773e-04, 0.0, 0.0),
    8: (2.9726, -1.8421e-02, 8.4578e-04, -1.662e-03, -3.3565e-03, -1.1178e-03, 7.5884e-04),
    9: (-20.0, 3.0852e-02, -5.4531e-02, 7.1141e-03, 1.0817e-03, 1.8454e-04, 1.6806e-04),
    10: (0.98256, 8.6396e-02, -1.1576e-01, 6.9426e-02, -2.7804e-02, 8.0448e-03, -1.022e-03),
    11: (-1.0, -7.4135e-03, -2.6931e-02, 2.1329e-02, -7.4233e-03, 1.6331e-03, -1.7639e-04),
    12: (3.0, 2.3096e-02, -3.9596e-02, 2.4146e-02, -1.2448e-02, 3.6069e-03, -3.779e-04),
    13: (-4.0027, -1.5001e-02, -7.0085e-03, 5.9306e-03, -2.5159e-03, 3.7442e-04, 1.8537e-06),
    14: (-1.1322, -4.9004e-02, 2.6225e-03, -8.0242e-04, 6.3336e-04, -1.5799e-04, 1.3257e-05),
    15: (-5.7862, -2.5015e-02, 3.1451e-03, -1.9846e-04, -1.2509e-05, 1.9163e-06, -5.8223e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671591B2/embodiment-3")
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
