"""US9019635B2/embodiment-6: miniature camera lens, 6 elements, 4.81 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.81 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.644, 0.746, (1.514, 56.8)),  # 1
    (-59.683, 0.03, None),
    (INF, 0.07, None),  # 3: stop
    (-19.928, 0.215, (1.634, 23.8)),
    (4.233, 0.519, None),  # 5
    (-75.426, 0.293, (1.583, 30.2)),
    (-16.124, 0.583, None),
    (-1.969, 0.319, (1.544, 55.9)),
    (-1.774, 0.08, None),
    (18.898, 1.257, (1.53, 55.8)),  # 10
    (-0.888, 0.075, None),
    (-0.994, 0.423, (1.535, 55.7)),
    (2.301, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.441, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.36125, -8.3765e-03, -2.4955e-03, -9.0322e-04, -1.4567e-02, 1.6565e-02, -9.2532e-03),
    2: (20.0, -2.3255e-02, 3.728e-02, -1.1036e-02, -3.8521e-02, 3.569e-02, -1.0374e-02),
    4: (-30.0, -3.3841e-02, 1.2746e-01, -9.7338e-02, 1.303e-02, 3.1229e-02, -9.1951e-03),
    5: (-11.229, 6.908e-03, 1.1049e-01, -9.2165e-02, 4.2668e-02, 7.5981e-03, 3.6162e-03),
    6: (-1.0, -1.4034e-01, -3.3696e-02, 4.044e-03, -1.4253e-02, -1.9669e-02, 1.6618e-02),
    7: (-1.0, -9.9023e-02, -3.9793e-02, 2.862e-02, -1.1348e-02, -8.4276e-03, 8.6275e-03),
    8: (-0.14133, 1.5727e-01, -1.6312e-01, 1.4487e-01, -7.8379e-02, 2.3381e-02, -3.0651e-03),
    9: (-0.97707, 1.0672e-01, -6.0942e-02, 4.5054e-02, -2.0444e-02, 4.7147e-03, -4.5758e-04),
    10: (-1.0, -8.116e-02, 4.657e-02, -1.7829e-02, 3.2375e-03, -1.0074e-04, -2.3168e-05),
    11: (-2.6913, -1.3955e-02, -3.7708e-03, 9.7148e-03, -4.2541e-03, 7.7004e-04, -5.0682e-05),
    12: (-3.4393, -4.3938e-03, 7.062e-03, -9.9534e-04, 1.7293e-05, 5.9423e-06, -3.4061e-07),
    13: (-8.8317, -2.0276e-02, 4.617e-03, -8.3517e-04, 9.0614e-05, -5.4776e-06, 1.4575e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019635B2/embodiment-6")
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
