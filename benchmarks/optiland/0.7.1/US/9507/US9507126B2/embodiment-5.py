"""US9507126B2/embodiment-5: miniature camera lens, 6 elements, 3.96 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.266, None),  # 1: stop
    (2.246, 0.621, (1.544, 55.9)),
    (8.113, 0.05, None),
    (2.852, 0.24, (1.639, 23.5)),
    (2.1, 0.382, None),  # 5
    (6.746, 0.835, (1.544, 55.9)),
    (-4.127, 0.306, None),
    (-1.091, 0.363, (1.639, 23.5)),
    (-2.132, 0.05, None),
    (1.639, 0.561, (1.544, 55.9)),  # 10
    (3.586, 0.378, None),
    (1.631, 0.526, (1.535, 55.7)),
    (1.213, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.48, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12383, -1.2627e-04, -5.4099e-03, -3.3894e-03, -2.9169e-03, 1.7372e-03, -2.0834e-03, 0.0),
    3: (-82.003, -3.217e-02, -7.8068e-02, 1.4478e-01, -1.4606e-01, 7.1185e-02, -1.4082e-02, 0.0),
    4: (-61.939, 1.1959e-01, -5.1951e-01, 7.8862e-01, -6.5743e-01, 2.9922e-01, -5.568e-02, 0.0),
    5: (-27.192, 1.9561e-01, -5.4167e-01, 7.2816e-01, -5.5021e-01, 2.1492e-01, -2.9301e-02, 0.0),
    6: (-85.234, 2.8233e-03, -8.8943e-02, 4.8739e-02, -1.5793e-02, -3.363e-02, 2.1942e-02, 0.0),
    7: (-8.9837, -6.8618e-02, 5.4958e-03, -6.3931e-02, 3.8001e-02, 2.0096e-03, -5.5167e-03, 8.5003e-04),
    8: (-0.93403, 1.5424e-01, -2.3427e-01, 1.7759e-01, -4.0767e-02, -7.0594e-03, 3.0905e-03, 0.0),
    9: (-8.7134, -1.4104e-01, 1.561e-02, 4.7887e-02, -1.751e-02, -2.1021e-03, 1.3355e-03, 0.0),
    10: (-3.6705, -1.5829e-02, -1.7644e-02, 4.3093e-03, -9.7069e-04, -2.8992e-04, 9.3386e-05, 0.0),
    11: (-37.048, 1.5697e-01, -1.6055e-01, 7.9375e-02, -2.5472e-02, 4.485e-03, -3.1635e-04, 0.0),
    12: (-1.6416, -2.7883e-01, 1.0724e-01, -2.6049e-02, 1.5287e-03, 1.0571e-03, -2.46e-04, 1.5705e-05),
    13: (-0.98085, -2.9834e-01, 1.468e-01, -5.6894e-02, 1.4982e-02, -2.3895e-03, 2.053e-04, -7.2541e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507126B2/embodiment-5")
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
