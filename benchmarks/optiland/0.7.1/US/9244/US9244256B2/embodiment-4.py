"""US9244256B2/embodiment-4: miniature camera lens, 5 elements, 3.62 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.62 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.081, None),  # 1: stop
    (3.156, 0.433, (1.544, 55.9)),
    (-50.527, 0.05, None),
    (3.109, 0.298, (1.639, 23.5)),
    (2.244, 0.3, None),  # 5
    (9.333, 0.557, (1.544, 55.9)),
    (-2.672, 0.477, None),
    (-0.559, 0.4, (1.639, 23.5)),
    (-1.154, 0.126, None),
    (1.396, 1.222, (1.544, 55.9)),  # 10
    (13.657, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.705, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2514, -1.5362e-02, -6.8169e-02, 3.9153e-01, -1.4119e+00, 2.1958e+00, -1.6917e+00, 4.9425e-01),
    3: (-90.0, 2.3497e-02, 1.4782e-01, -1.3362e+00, 2.5562e+00, -2.7753e+00, 1.7598e+00, -5.1058e-01),
    4: (-89.482, 3.2031e-01, -8.2337e-01, 1.6675e+00, -3.3245e+00, 3.9769e+00, -2.4023e+00, 5.7641e-01),
    5: (-2.6588, -9.8371e-02, 1.2941e-01, -3.4377e-02, -7.2599e-01, 1.2343e+00, -8.417e-01, 2.2497e-01),
    6: (56.347, -1.2799e-01, -2.8798e-02, -8.6162e-03, 1.6186e-01, -4.8761e-01, 4.5181e-01, -1.2526e-01),
    7: (-2.542, -1.029e-01, -7.3456e-02, -1.0539e-01, 4.3051e-01, -5.1746e-01, 3.0209e-01, -6.6716e-02),
    8: (-1.4543, 3.6263e-01, -1.5857e+00, 2.6144e+00, -2.0087e+00, 6.3915e-01, 2.6378e-02, -4.1317e-02),
    9: (-0.90541, 2.0548e-01, -5.3815e-01, 6.872e-01, -4.2542e-01, 1.386e-01, -2.2715e-02, 1.7758e-03),
    10: (-2.0208, -1.5227e-01, 8.7624e-02, -4.2065e-02, 1.3764e-02, -3.05e-03, 4.0302e-04, -2.2552e-05),
    11: (29.859, 4.7178e-02, -6.039e-02, 2.887e-02, -8.6037e-03, 1.5321e-03, -1.4965e-04, 6.0933e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244256B2/embodiment-4")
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
