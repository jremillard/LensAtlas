"""US11314050B2/embodiment-4: miniature camera lens, 8 elements, 5.16 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.16 / 1.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.578, None),  # 1: stop
    (3.616, 0.788, (1.545, 56.1)),
    (-441.899, 0.05, None),
    (2.639, 0.28, (1.669, 19.5)),
    (2.057, 0.366, None),  # 5
    (INF, 0.249, None),
    (15.083, 0.29, (1.669, 19.5)),
    (63.676, 0.05, None),
    (95.335, 0.3, (1.662, 20)),
    (5.268, 0.101, None),  # 10
    (INF, -0.058, None),
    (9.356, 1.129, (1.544, 56)),
    (-12.315, 0.212, None),
    (4.603, 0.52, (1.555, 46.7)),
    (2.785, 0.119, None),  # 15
    (1.665, 0.518, (1.544, 56)),
    (17.241, 0.768, None),
    (-11.677, 0.43, (1.534, 55.9)),
    (2.573, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.478, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.026519, 2.6894e-03, 4.6335e-03, -6.2205e-03, 4.6607e-03, -1.8506e-03, 3.9136e-04, -3.4043e-05, 0.0, 0.0),
    3: (-99.0, 4.2721e-03, 3.4587e-03, -1.6987e-03, 5.7709e-04, -8.1603e-05, -3.0153e-06, 0.0, 0.0, 0.0),
    4: (-5.9466, -6.2726e-03, -1.5104e-02, 2.3011e-02, -1.7891e-02, 8.274e-03, -2.1524e-03, 2.3636e-04, 0.0, 0.0),
    5: (-4.5336, 1.4806e-03, -1.9432e-02, 1.3742e-02, -5.4534e-03, 8.56e-04, -2.8154e-05, 0.0, 0.0, 0.0),
    7: (48.994, 1.2128e-02, -4.0352e-02, 2.988e-03, -2.3333e-03, 3.0819e-03, -6.8927e-04, 0.0, 0.0, 0.0),
    8: (0.0, 6.9446e-02, -8.3295e-02, 3.3598e-02, -6.636e-03, 5.8919e-04, 0.0, 0.0, 0.0, 0.0),
    9: (-99.0, -2.9498e-03, -3.5249e-02, 4.961e-02, -2.4833e-02, 5.34e-03, -4.2561e-04, 0.0, 0.0, 0.0),
    10: (4.1306, -6.1994e-02, 8.907e-03, 1.0122e-02, -3.9634e-03, -3.1863e-04, 3.1296e-04, -3.7362e-05, 0.0, 0.0),
    12: (7.8608, 4.1759e-03, -2.4472e-02, 2.1278e-02, -8.3443e-03, 1.6894e-03, -1.7006e-04, 6.8725e-06, 0.0, 0.0),
    13: (22.03, -2.0986e-02, -5.0104e-03, 2.2583e-03, -8.7975e-04, 4.3014e-04, -1.1375e-04, 1.139e-05, 0.0, 0.0),
    14: (-62.016, 8.1004e-03, 4.9346e-03, -1.7958e-02, 1.1303e-02, -4.3596e-03, 1.0638e-03, -1.4391e-04, 7.9921e-06, 0.0),
    15: (-5.0806, -1.9209e-01, 1.4016e-01, -7.5469e-02, 2.6357e-02, -6.0659e-03, 9.0863e-04, -7.915e-05, 2.9778e-06, 0.0),
    16: (-0.70799, -9.2597e-02, 2.0038e-02, -1.223e-02, 2.7647e-03, 1.8258e-04, -2.123e-04, 3.8066e-05, -2.2151e-06, 0.0),
    17: (7.0623, 1.3218e-01, -1.0891e-01, 4.0161e-02, -8.7531e-03, 1.0802e-03, -5.2813e-05, -3.1462e-06, 5.1803e-07, -1.8784e-08),
    18: (9.3687, -8.8703e-02, -3.923e-03, 1.704e-02, -5.9077e-03, 1.0355e-03, -1.0717e-04, 6.6372e-06, -2.2828e-07, 3.365e-09),
    19: (-1.5501, -1.1052e-01, 3.2182e-02, -5.0862e-03, 3.3324e-04, 2.3243e-05, -6.5473e-06, 5.5635e-07, -2.2452e-08, 3.6254e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11314050B2/embodiment-4")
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
