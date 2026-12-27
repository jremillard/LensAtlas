"""US10914919B2/embodiment-2: miniature camera lens, 7 elements, 5.4 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.4 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.637, 1.201, (1.545, 56.1)),  # 1
    (-9.552, -0.016, None),
    (INF, 0.155, None),  # 3: stop
    (10.489, 0.16, (1.66, 20.4)),
    (2.529, 0.267, None),  # 5
    (11.827, 0.262, (1.614, 26)),
    (3.543, 0.35, None),
    (7.763, 0.16, (1.639, 23.5)),
    (4.251, 0.035, None),
    (4.289, 0.225, (1.688, 18.7)),  # 10
    (19.013, 0.676, None),
    (1.749, 0.211, (1.544, 55.9)),
    (1.279, 0.484, None),
    (-5.043, 0.561, (1.688, 18.7)),
    (-17.903, 0.2, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.103, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.22766, 1.4912e-03, 3.5588e-03, -3.6777e-03, 2.3606e-03, -5.2752e-04, 0.0, 0.0),
    2: (-54.856, 1.0413e-02, 2.8248e-02, -3.4511e-02, 1.8313e-02, -4.9013e-03, 5.4e-04, 0.0),
    4: (-79.199, -1.3559e-01, 3.7303e-01, -4.1241e-01, 2.5615e-01, -8.6127e-02, 1.2196e-02, 0.0),
    5: (-9.1163, -1.0343e-01, 3.9738e-01, -3.2838e-01, 1.6326e-01, -1.1769e-02, 0.0, 0.0),
    6: (-4.8382, -3.8612e-02, 1.2885e-01, -2.3027e-02, -3.4149e-02, 3.8434e-02, -8.1045e-03, 0.0),
    7: (6.0228, -2.995e-02, 6.6405e-03, 3.5932e-02, -7.6446e-02, 2.663e-02, -1.3644e-02, 0.0),
    8: (-3.8499, 6.3122e-02, -4.7927e-01, 6.8554e-01, -1.5794e+00, 2.5526e+00, -2.11e+00, 6.5852e-01),
    9: (-82.589, -5.3406e-03, 2.4855e-01, -1.3484e+00, 2.4269e+00, -2.3204e+00, 1.1864e+00, -2.473e-01),
    10: (-42.683, -2.7318e-01, 6.4502e-01, -5.9889e-01, 3.1603e-01, -9.4956e-02, 1.1653e-02, 0.0),
    11: (86.098, -2.0472e-01, 2.6392e-01, 1.122e-02, -1.2414e-01, 5.6797e-02, -8.263e-03, 0.0),
    12: (-12.33, -1.8032e-01, -3.0002e-01, 5.2843e-01, -3.7546e-01, 1.3646e-01, -2.325e-02, 1.3091e-03),
    13: (-3.1109, -2.9604e-01, 1.2531e-01, -5.1007e-03, -3.4137e-02, 2.0267e-02, -5.0364e-03, 4.7582e-04),
    14: (-47.733, -1.7719e-01, 3.4155e-01, -3.1854e-01, 1.5489e-01, -4.1309e-02, 5.745e-03, -3.2467e-04),
    15: (66.043, -3.3778e-01, 3.8233e-01, -2.2757e-01, 7.2672e-02, -1.2015e-02, 8.3175e-04, -4.3169e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914919B2/embodiment-2")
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
