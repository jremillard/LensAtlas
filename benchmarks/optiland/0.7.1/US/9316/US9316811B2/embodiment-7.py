"""US9316811B2/embodiment-7: miniature camera lens, 6 elements, 4.87 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.87 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.31, None),  # 1: stop
    (1.883, 0.9, (1.544, 55.9)),
    (-13.691, 0.051, None),
    (-4.373, 0.25, (1.65, 21.4)),
    (39.361, 0.232, None),  # 5
    (5.086, 0.32, (1.544, 55.9)),
    (6.658, 0.327, None),
    (-11.974, 0.3, (1.607, 26.6)),
    (-6.11, 0.243, None),
    (-45.12, 0.76, (1.544, 55.9)),  # 10
    (5.153, 0.262, None),
    (2.884, 0.99, (1.535, 55.7)),
    (2.112, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.536, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.032438, -6.2195e-03, -1.3335e-02, 3.5457e-02, -6.6414e-02, 5.0415e-02, -1.8547e-02, 1.811e-03),
    3: (-1.0, -7.3281e-02, 1.3322e-01, -1.9143e-01, 2.0456e-01, -1.4194e-01, 3.9229e-02, -5.4533e-04),
    4: (-66.366, -1.0905e-01, 3.5754e-01, -5.3415e-01, 5.3813e-01, -3.0868e-01, 7.3675e-02, -1.0706e-03),
    5: (-1.0, 2.0799e-02, 5.2065e-02, 2.4438e-02, -1.5204e-01, 1.7926e-01, -6.506e-02, 1.9299e-03),
    6: (-21.886, -6.3093e-02, -6.4467e-02, 1.7759e-01, -2.7425e-01, 2.2545e-01, -6.0702e-02, 6.8547e-05),
    7: (-1.0, -5.3398e-02, 2.5324e-02, -1.61e-02, -1.6767e-01, 3.2854e-01, -2.3545e-01, 6.3236e-02),
    8: (-1.1582, -1.608e-03, 2.8309e-01, -9.4995e-01, 1.4777e+00, -1.2754e+00, 5.7667e-01, -1.0829e-01),
    9: (-6.7431, 1.3e-01, -1.7086e-01, 5.9361e-02, 4.8313e-02, -5.8002e-02, 2.1456e-02, -2.7278e-03),
    10: (-32.76, 1.4526e-01, -2.9868e-01, 2.7178e-01, -1.8089e-01, 7.4614e-02, -1.6386e-02, 1.4919e-03),
    11: (-37.621, 3.4965e-02, -3.5036e-02, 1.354e-02, -3.5095e-03, 6.03e-04, -5.8112e-05, 2.2646e-06),
    12: (-1.8133, -1.3388e-01, 5.8881e-02, -1.6705e-02, 2.9894e-03, -3.17e-04, 1.8081e-05, -4.2558e-07),
    13: (-1.128, -1.1126e-01, 3.7732e-02, -9.9372e-03, 1.6638e-03, -1.6431e-04, 8.6248e-06, -1.8189e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316811B2/embodiment-7")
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
