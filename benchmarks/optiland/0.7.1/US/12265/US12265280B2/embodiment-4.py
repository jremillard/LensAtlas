"""US12265280B2/embodiment-4: miniature camera lens, 7 elements, 5.997 mm, f/1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.997 / 1.79
HALF_FIELD = 43.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.654, None),  # 1: stop
    (2.204, 1.005, (1.4959, 81.65)),
    (7.43, 0.254, None),
    (12.929, 0.237, (1.67, 19.39)),
    (7.576, 0.415, None),  # 5
    (-345.614, 0.268, (1.661, 20.53)),
    (-147.126, 0.241, None),
    (-246.416, 0.408, (1.5346, 55.69)),
    (-1049.998, 0.525, None),
    (4.797, 0.349, (1.5672, 37.28)),  # 10
    (4.532, 0.467, None),
    (3.22, 0.509, (1.5444, 55.82)),
    (17.766, 0.981, None),
    (-2.114, 0.426, (1.5346, 55.69)),
    (-179.685, 0.305, None),  # 15
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.74226, 4.8629e-03, 1.528e-02, -2.8488e-02, 3.5097e-02, -2.6543e-02, 1.2552e-02, -3.6082e-03, 5.7696e-04, -3.9422e-05),
    3: (-72.006, 1.7015e-02, -9.7183e-03, 1.7674e-03, 4.6509e-03, -5.9415e-03, 3.5073e-03, -1.1559e-03, 2.0535e-04, -1.5511e-05),
    4: (47.677, -5.1382e-03, 2.156e-03, 1.1849e-02, -1.9101e-02, 1.8568e-02, -1.1517e-02, 4.4457e-03, -9.5537e-04, 8.6539e-05),
    5: (18.175, -1.3746e-04, 5.4941e-03, 1.0239e-02, -2.3788e-02, 3.2848e-02, -2.7569e-02, 1.3922e-02, -3.8455e-03, 4.5814e-04),
    6: (-120.0, -2.3445e-02, -1.8778e-02, 2.8894e-02, -2.7826e-02, 1.3539e-02, -6.2238e-04, -2.6832e-03, 1.3214e-03, -2.0956e-04),
    7: (-98.998, -2.1764e-02, -3.0904e-02, 6.4386e-02, -9.2903e-02, 8.7129e-02, -5.1591e-02, 1.8599e-02, -3.6298e-03, 2.8674e-04),
    8: (204.4, -2.6218e-02, -9.1463e-03, 1.9211e-02, -3.7995e-02, 3.9906e-02, -2.4624e-02, 8.9313e-03, -1.7186e-03, 1.3399e-04),
    9: (99.0, -4.0893e-02, 2.5137e-02, -3.3248e-02, 2.8359e-02, -1.7592e-02, 7.408e-03, -1.9743e-03, 3.0046e-04, -1.9643e-05),
    10: (-5.8995, -8.4938e-02, 5.0838e-02, -2.984e-02, 1.4058e-02, -5.6748e-03, 1.7028e-03, -3.4086e-04, 3.9518e-05, -1.947e-06),
    11: (-14.573, -9.9893e-02, 4.8071e-02, -2.1286e-02, 7.9677e-03, -2.4136e-03, 5.0847e-04, -6.5242e-05, 4.5178e-06, -1.2933e-07),
    12: (-1.7625, -2.4063e-02, -3.057e-03, -1.0286e-04, 1.3766e-04, -6.9982e-06, -1.2857e-06, 1.6825e-07, -7.4323e-09, 1.1741e-10),
    13: (7.8705, 2.8104e-02, -1.5719e-02, 2.6857e-03, -1.3494e-04, -2.8779e-05, 6.2669e-06, -5.3871e-07, 2.2443e-08, -3.6993e-10),
    14: (-2.4166, -1.6136e-02, 5.0774e-03, -4.2818e-04, 2.1571e-06, 2.109e-06, -1.6627e-07, 6.1135e-09, -1.156e-10, 9.1006e-13),
    15: (-117.75, -2.165e-02, 6.8742e-03, -1.6559e-03, 2.4125e-04, -2.1307e-05, 1.1567e-06, -3.7732e-08, 6.7863e-10, -5.178e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12265280B2/embodiment-4")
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
