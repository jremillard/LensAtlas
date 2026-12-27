"""US9366845B2/embodiment-8: miniature camera lens, 7 elements, 3.93 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.93 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.857, 0.531, (1.571, 50.9)),  # 1
    (31.734, 0.035, None),
    (INF, 0.035, None),  # 3: stop
    (3.143, 0.258, (1.639, 23.5)),
    (1.717, 0.252, None),  # 5
    (4.144, 0.216, (1.544, 55.9)),
    (4.145, 0.195, None),
    (5.722, 0.489, (1.544, 55.9)),
    (-11.474, 0.252, None),
    (-1.798, 0.385, (1.639, 23.5)),  # 10
    (-3.284, 0.039, None),
    (2.126, 0.463, (1.544, 55.9)),
    (2.296, 0.233, None),
    (1.425, 0.625, (1.544, 55.9)),
    (1.259, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.1761, 4.0813e-03, -2.2041e-02, 4.9702e-02, -6.5378e-02, 4.5669e-02, -1.7001e-02, 0.0),
    2: (90.0, -1.311e-01, 3.5326e-01, -5.0652e-01, 3.9105e-01, -1.4361e-01, 1.0912e-02, 0.0),
    4: (-30.017, -1.747e-01, 4.0095e-01, -5.1539e-01, 3.8355e-01, -1.5354e-01, 2.7689e-02, 0.0),
    5: (-13.461, 1.1423e-01, -2.3576e-01, 4.9483e-01, -5.7329e-01, 3.2351e-01, -5.4749e-02, 0.0),
    6: (-2.9109, -5.4677e-03, -2.1816e-02, 2.8708e-02, -4.5589e-02, 2.9753e-02, -8.8348e-03, 0.0),
    7: (-11.96, -5.3977e-03, -7.6666e-03, -2.2734e-03, -6.0752e-03, -6.6535e-07, 0.0, 0.0),
    8: (-71.358, -3.1019e-02, -2.8856e-02, -1.0251e-02, 5.5126e-03, 5.7768e-07, 0.0, 0.0),
    9: (72.694, -1.2591e-01, 1.1963e-01, -1.1064e-01, -1.2138e-01, 3.0594e-01, -2.0517e-01, 4.5153e-02),
    10: (0.79135, -3.716e-02, 2.658e-01, -4.1743e-01, 3.9905e-01, -1.718e-01, 2.4453e-02, 0.0),
    11: (-1.8296, -1.7589e-01, 2.6897e-01, -2.9924e-01, 2.1874e-01, -8.061e-02, 1.1557e-02, 0.0),
    12: (-7.8325, -4.3177e-02, 3.7571e-02, -8.249e-02, 5.0484e-02, -1.8279e-02, 3.019e-03, 0.0),
    13: (-16.482, -7.1026e-03, 1.0375e-02, -2.6953e-02, 1.1229e-02, -1.7063e-03, 8.1918e-05, 0.0),
    14: (-2.4885, -3.7824e-01, 1.9106e-01, -5.8441e-02, 1.3525e-02, -2.2716e-03, 2.3113e-04, -1.0303e-05),
    15: (-1.6844, -2.8445e-01, 1.671e-01, -7.5149e-02, 2.2737e-02, -4.1796e-03, 4.1497e-04, -1.6948e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-8")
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
