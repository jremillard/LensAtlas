"""US10073249B2/embodiment-12: miniature camera lens, 6 elements, 3.69 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.69 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.597, 0.449, (1.64, 23.3)),  # 1
    (2.714, 0.1, None),
    (INF, 0.029, None),  # 3: stop
    (1.9, 0.616, (1.544, 55.9)),
    (23.088, 0.153, None),  # 5
    (1.983, 0.213, (1.64, 23.3)),
    (2.084, 0.68, None),
    (12.498, 0.45, (1.544, 55.9)),
    (19.231, 0.214, None),
    (8.377, 0.735, (1.64, 23.3)),  # 10
    (-1.223, 0.122, None),
    (-8.294, 0.344, (1.64, 23.3)),
    (0.982, 0.55, None),
    (INF, 0.195, (1.517, 64.2)),
    (INF, 0.398, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-15.304, -2.6308e-02, -3.7242e-04, 4.4041e-03, 6.8321e-04, -7.543e-04, 0.0, 0.0),
    2: (-6.6318, -5.6497e-02, -2.8739e-03, 3.0564e-02, -5.8183e-03, -4.0024e-03, 0.0, 0.0),
    4: (-1.6852, -1.9313e-02, -7.6546e-03, -7.4821e-04, -5.8926e-04, -2.5146e-04, -6.2893e-03, 0.0),
    5: (-30.0, -1.0363e-01, 6.5679e-02, -1.028e-01, 3.8713e-02, 1.0061e-02, -1.1098e-02, 0.0),
    6: (-1.8831, -1.9177e-01, 7.5881e-03, -6.1294e-02, 5.5757e-02, 2.1093e-03, -4.9023e-03, 0.0),
    7: (-3.2577, -9.1807e-02, -6.4161e-02, 2.6505e-02, 3.3994e-02, -2.2445e-02, 4.3913e-03, 0.0),
    8: (19.446, -2.316e-02, -2.2396e-02, 3.0031e-02, -2.5402e-02, 2.2745e-04, 6.3339e-03, -1.4175e-03),
    9: (-30.0, -1.2021e-01, 8.3615e-03, 1.1464e-02, -1.5147e-02, 3.6357e-03, 9.9384e-04, 0.0),
    10: (-18.74, -7.945e-02, -2.2903e-02, 6.0398e-02, -6.1923e-02, 2.5556e-02, -2.8326e-03, -4.5197e-04),
    11: (-8.5467, -6.8306e-02, 8.2573e-02, -5.2199e-02, 2.1977e-02, -5.3073e-03, 6.3643e-04, -2.9927e-05),
    12: (-24.745, -1.856e-01, 1.2646e-01, -6.7787e-02, 2.6838e-02, -5.9334e-03, 6.3013e-04, -2.5128e-05),
    13: (-6.9875, -9.8455e-02, 5.2774e-02, -2.1198e-02, 5.467e-03, -8.7101e-04, 7.6494e-05, -2.7817e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-12")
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
