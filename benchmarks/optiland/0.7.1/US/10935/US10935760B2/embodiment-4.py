"""US10935760B2/embodiment-4: miniature camera lens, 7 elements, 4.32 mm, f/1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.32 / 1.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.114, 0.623, (1.545, 56.1)),  # 1
    (-62.363, 0.056, None),
    (INF, 0.049, None),  # 3: stop
    (-8.809, 0.3, (1.669, 19.5)),
    (41.024, 0.256, None),  # 5
    (6.357, 0.255, (1.534, 55.9)),
    (6.993, 0.398, None),
    (-38.082, 0.295, (1.614, 26)),
    (14.049, 0.1, None),
    (3.404, 0.248, (1.66, 20.4)),  # 10
    (3.25, 0.284, None),
    (3.83, 0.98, (1.544, 56)),
    (-6.607, 0.717, None),
    (37.846, 0.39, (1.534, 55.9)),
    (1.737, 0.4, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.103, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.2321, 4.3951e-03, 7.5587e-03, -3.1619e-02, 3.4151e-02, -2.2505e-02, 4.9354e-03, 0.0, 0.0, 0.0),
    2: (-0.000000004927, -4.6671e-03, -1.3907e-02, 6.8571e-03, -6.0423e-03, 1.5964e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-2.4088, 4.1735e-02, -1.0131e-02, -1.9458e-02, 4.0897e-02, -2.2671e-02, 5.0278e-03, 0.0, 0.0, 0.0),
    5: (89.999, 4.1193e-02, -5.1491e-02, 5.1859e-02, -3.0835e-02, 1.2612e-02, 0.0, 0.0, 0.0, 0.0),
    6: (2.8895, -1.4909e-02, -4.9526e-02, 5.4315e-03, 1.7905e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-86.726, 3.8122e-02, -9.2475e-02, 7.5348e-02, -7.4708e-02, 5.2463e-02, -1.5031e-02, 0.0, 0.0, 0.0),
    8: (90.0, -7.3663e-02, 1.7509e-01, -4.5631e-01, 5.3384e-01, -3.4443e-01, 8.3857e-02, 0.0, 0.0, 0.0),
    9: (-90.0, -2.7074e-01, 4.8156e-01, -7.644e-01, 6.7499e-01, -3.3088e-01, 6.7935e-02, 0.0, 0.0, 0.0),
    10: (-85.963, -1.4452e-01, 3.2336e-02, 3.0855e-02, -5.5917e-02, 3.3623e-02, -6.9572e-03, 0.0, 0.0, 0.0),
    11: (-26.148, -1.1107e-01, 3.6501e-02, 8.3033e-03, -1.0915e-02, 3.2628e-03, -3.1039e-04, -1.1408e-05, 0.0, 0.0),
    12: (-13.025, -7.2971e-03, -6.1124e-03, -2.7649e-03, 5.9519e-03, -3.4883e-03, 9.5005e-04, -1.333e-04, 9.3971e-06, -2.6455e-07),
    13: (-67.259, -2.4055e-02, 4.4332e-02, -4.4949e-02, 2.5105e-02, -8.4989e-03, 1.8029e-03, -2.3584e-04, 1.7409e-05, -5.5358e-07),
    14: (90.0, -2.4784e-01, 1.7466e-01, -9.468e-02, 3.5865e-02, -8.6254e-03, 1.2899e-03, -1.1666e-04, 5.8571e-06, -1.2557e-07),
    15: (-8.1397, -8.4646e-02, 4.7781e-02, -1.9179e-02, 5.078e-03, -8.8543e-04, 1.008e-04, -7.1931e-06, 2.9129e-07, -5.0997e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-4")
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
