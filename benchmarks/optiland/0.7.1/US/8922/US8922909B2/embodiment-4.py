"""US8922909B2/embodiment-4: miniature camera lens, 5 elements, 3.68 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.68 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.248, None),  # 1: stop
    (1.847, 0.526, (1.544, 55.9)),
    (-50.954, 0.03, None),
    (2.148, 0.22, (1.64, 23.3)),
    (1.319, 0.34, None),  # 5
    (-48.887, 0.539, (1.544, 55.9)),
    (-2.701, 0.458, None),
    (-0.635, 0.294, (1.64, 23.3)),
    (-1.057, 0.03, None),
    (1.335, 1.123, (1.544, 55.9)),  # 10
    (2.25, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.554, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0829, -9.1391e-03, -3.9936e-04, 3.452e-03, -8.7179e-02, 2.2756e-01, -2.3055e-01, 6.7784e-02),
    3: (0.0, 3.7581e-02, 5.1245e-02, -4.8719e-02, -1.7981e-01, 2.8399e-01, -2.4277e-01, 7.7891e-02),
    4: (-18.753, 3.4444e-02, -2.1882e-02, -5.0533e-02, -3.1008e-02, -7.4777e-02, 5.8911e-03, 4.2469e-02),
    5: (-6.2538, 5.918e-02, -9.5912e-03, -4.0733e-01, 1.532e+00, -2.9676e+00, 2.6898e+00, -9.0369e-01),
    6: (-1.0, -6.3131e-02, -4.9236e-03, 5.4422e-03, -1.3181e-02, -3.8945e-02, 2.9359e-01, -1.8213e-01),
    7: (3.9699, 1.2672e-04, -1.4563e-01, 4.2826e-01, -6.789e-01, 6.3172e-01, -2.2629e-01, 2.8689e-02),
    8: (-3.8803, -2.4898e-01, 2.5654e-01, -4.3146e-02, -3.4223e-02, 1.3252e-02, 2.3847e-02, -1.6582e-02),
    9: (-0.74308, 9.2494e-02, 9.6358e-03, 3.4183e-02, -2.2157e-03, -4.716e-03, -1.5381e-03, 6.6311e-04),
    10: (-15.877, -1.0634e-01, 5.2878e-02, -3.0336e-02, 1.0604e-02, -1.5962e-03, 6.9786e-05, 8.0575e-07),
    11: (-10.475, -5.1258e-02, 1.2411e-02, -3.9218e-03, 5.5943e-04, 4.4047e-06, -1.1802e-05, 1.021e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922909B2/embodiment-4")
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
