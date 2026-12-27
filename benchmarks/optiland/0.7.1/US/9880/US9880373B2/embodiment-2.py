"""US9880373B2/embodiment-2: miniature camera lens, 5 elements, 5.99 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.99 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.611, 1.098, (1.515, 56.5)),  # 1
    (-29.842, 0.0, None),
    (INF, 0.253, None),  # 3: stop
    (-4.909, 0.24, (1.66, 20.4)),
    (INF, 0.135, None),  # 5
    (-5.406, 0.32, (1.66, 20.4)),
    (-8.069, 0.806, None),
    (-8.415, 1.135, (1.544, 56)),
    (4.039, 0.196, None),
    (6.153, 0.731, (1.66, 20.4)),  # 10
    (12.452, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.573, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.5987, 4.4978e-02, -2.8449e-04, 4.9676e-03, -3.0291e-03, 2.1836e-04, 0.0, 0.0),
    2: (10.0, 1.9102e-02, -2.935e-02, 1.208e-02, -1.1846e-02, 1.1314e-02, 0.0, 0.0),
    4: (-25.931, 4.9028e-02, -2.78e-01, 5.4089e-01, -7.4438e-01, 6.7813e-01, -2.6045e-01, 0.0),
    5: (0.0, 2.2939e-02, -4.2737e-01, 2.5999e-01, 3.8712e-01, -5.2948e-01, 1.6669e-01, 0.0),
    6: (0.00000000000000018992, -1.7172e-02, 3.9204e-02, -1.3322e+00, 3.5906e+00, -3.7789e+00, 1.4062e+00, 1.8509e-08),
    7: (-1.0, 8.0921e-02, 4.9947e-02, -2.2926e-01, 7.2112e-01, -7.8578e-01, 2.8943e-01, -5.8601e-07),
    8: (0.83103, -2.9569e-02, -2.1878e-02, 2.3826e-02, -1.2924e-02, 5.0207e-03, -7.7064e-04, 8.003e-06),
    9: (-31.636, 3.262e-02, -5.1966e-02, 2.8496e-02, -9.2634e-03, 1.7871e-03, -1.8903e-04, 8.3346e-06),
    10: (-1.3963, -1.0473e-02, -2.6951e-02, 1.6894e-02, -4.8098e-03, 7.4907e-04, -6.1182e-05, 1.9543e-06),
    11: (0.000000030395, -1.7398e-02, -1.5236e-02, 8.33e-03, -1.9567e-03, 2.6014e-04, -1.9291e-05, 6.0075e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9880373B2/embodiment-2")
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
