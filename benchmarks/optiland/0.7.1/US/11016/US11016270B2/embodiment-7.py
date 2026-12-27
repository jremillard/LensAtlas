"""US11016270B2/embodiment-7: miniature camera lens, 7 elements, 3.65 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.65 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.561, 0.405, (1.545, 56.1)),  # 1
    (3.192, 0.034, None),
    (INF, 0.113, None),  # 3: stop
    (4.955, 0.427, (1.544, 56)),
    (-4.559, -0.133, None),  # 5
    (INF, 0.163, None),
    (4.908, 0.26, (1.669, 19.5)),
    (2.356, 0.281, None),
    (-11.314, 0.443, (1.545, 49)),
    (4.054, 0.042, None),  # 10
    (1.33, 0.376, (1.544, 56)),
    (6.612, 0.381, None),
    (-2.478, 0.576, (1.544, 56)),
    (-1.088, 0.105, None),
    (3.358, 0.519, (1.545, 50)),  # 15
    (0.878, 0.729, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.2788, -3.7808e-02, 4.4607e-03, -1.5076e-02, 3.4326e-03, 6.3478e-05, 0.0, 0.0),
    2: (-7.7699, -1.1873e-01, -3.2644e-02, 5.3872e-02, -1.3632e-02, 0.0, 0.0, 0.0),
    4: (-0.97676, -1.6157e-01, -1.0173e-01, 1.8707e-01, -7.8182e-02, 0.0, 0.0, 0.0),
    5: (-43.58, -1.3998e-01, 4.1276e-02, 2.5082e-02, -4.155e-02, 9.3599e-03, 0.0, 0.0),
    7: (11.274, -9.0132e-02, 6.4753e-02, -1.2642e-01, 6.3608e-02, -1.1356e-02, 0.0, 0.0),
    8: (-1.1999, -6.7981e-02, 6.6826e-02, -1.525e-01, 1.3002e-01, -5.7588e-02, 1.0473e-02, 0.0),
    9: (46.293, -2.8461e-02, 2.5464e-02, -2.2859e-02, -1.274e-04, -3.8849e-03, 1.146e-02, -3.5278e-03),
    10: (-92.88, -3.8462e-01, 3.6754e-01, -3.3867e-01, 2.557e-01, -1.4113e-01, 4.9681e-02, -7.2976e-03),
    11: (-8.1026, -9.806e-03, -1.6363e-04, -1.7617e-01, 2.2307e-01, -1.2825e-01, 3.5643e-02, -3.7849e-03),
    12: (9.7011, 1.601e-01, -2.2764e-01, 2.9208e-02, 8.4445e-02, -6.6025e-02, 2.0496e-02, -2.3299e-03),
    13: (-9.6436, -4.7506e-02, -6.1851e-02, 5.7397e-02, 4.7627e-03, -1.3362e-02, 3.8789e-03, -3.6574e-04),
    14: (-1.842, 9.8805e-02, -1.7169e-01, 1.1296e-01, -2.2473e-02, -1.577e-03, 1.0048e-03, -8.8493e-05),
    15: (-99.0, -7.8076e-02, -9.1079e-02, 1.3435e-01, -8.4227e-02, 2.6846e-02, -4.1441e-03, 2.4574e-04),
    16: (-4.776, -9.0497e-02, 4.0635e-02, -1.2925e-02, 2.523e-03, -2.9301e-04, 1.8453e-05, -4.8455e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016270B2/embodiment-7")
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
