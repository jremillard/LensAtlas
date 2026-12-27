"""US9835822B2/embodiment-8: miniature camera lens, 8 elements, 6.05 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.05 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (3.225, 0.789, (1.544, 55.9)),
    (7.663, 0.168, None),
    (4.692, 0.346, (1.64, 23.3)),
    (3.243, 0.314, None),  # 5
    (5.692, 0.476, (1.544, 55.9)),
    (12.098, 0.46, None),
    (14.559, 0.724, (1.544, 55.9)),
    (-7.823, 0.353, None),
    (-1.743, 0.289, (1.64, 23.3)),  # 10
    (-3.14, 0.226, None),
    (6.722, 0.364, (1.64, 23.3)),
    (13.416, 0.102, None),
    (17.648, 0.972, (1.544, 55.9)),
    (-2.025, 0.432, None),  # 15
    (-17.447, 0.788, (1.53, 55.8)),
    (1.646, 1.05, None),
    (INF, 0.316, (1.517, 64.2)),
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.97327, 2.7811e-04, 1.0603e-03, 3.3103e-04, -4.2729e-04, 3.2854e-04, -6.0799e-05),
    3: (13.914, -1.0851e-02, 8.5807e-03, -1.722e-03, 1.2047e-04, 1.4342e-04, 2.8783e-05),
    4: (-10.179, -2.893e-02, 1.2086e-02, -3.0661e-03, 3.4757e-05, 9.7425e-05, 2.3134e-06),
    5: (-5.7767, -1.4065e-02, 6.4812e-03, -1.2735e-03, 8.4359e-05, -8.2394e-05, 1.6483e-05),
    6: (-5.284, -1.9697e-03, 2.4629e-04, 1.5592e-04, -6.5196e-05, 0.0, 0.0),
    7: (-12.252, -8.8286e-03, 6.5023e-04, -1.3966e-04, -6.0865e-05, 0.0, 0.0),
    8: (-26.542, -1.4866e-02, -1.5743e-03, 3.4251e-04, -5.0557e-05, -1.5725e-05, 2.1634e-06),
    9: (-1.6034, -1.0663e-02, -2.4323e-03, 2.1082e-04, -1.1461e-06, -2.917e-08, 8.876e-07),
    10: (-2.1244, 3.4762e-02, -1.585e-02, 4.0076e-03, -6.7647e-04, 8.5997e-05, -6.005e-06),
    11: (-4.7602, 1.0584e-02, -5.1466e-03, 1.1666e-03, -1.7611e-04, 1.9016e-05, -9.2073e-07),
    12: (2.1182, -1.4918e-02, 2.5301e-03, -3.8897e-04, 1.7863e-05, 6.762e-07, -1.2743e-07),
    13: (-20.0, -3.5137e-04, -3.6027e-04, -1.1243e-05, -1.5867e-06, 0.0, 0.0),
    14: (-20.0, -4.3273e-03, 4.4821e-05, 5.3925e-07, -1.2113e-07, 0.0, 0.0),
    15: (-6.6776, -2.2862e-03, -1.6718e-04, 3.7849e-04, -6.1384e-05, 3.7687e-06, -8.2605e-08),
    16: (2.8072, -1.5713e-02, 7.487e-04, -1.331e-06, 3.5705e-07, 4.1296e-09, -1.9486e-09),
    17: (-6.8316, -6.8908e-03, 4.7037e-04, -2.648e-05, 8.0096e-07, -1.772e-08, 2.614e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835822B2/embodiment-8")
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
