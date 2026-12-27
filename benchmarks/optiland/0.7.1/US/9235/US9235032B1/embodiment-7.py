"""US9235032B1/embodiment-7: miniature camera lens, 6 elements, 4.42 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.42 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.807, 0.751, (1.535, 55.7)),
    (-22.363, 0.08, None),
    (-13.687, 0.26, (1.65, 21.4)),
    (6.461, 0.451, None),  # 5
    (-89.423, 0.61, (1.53, 55.8)),
    (46.785, 0.182, None),
    (-2.453, 0.461, (1.535, 55.7)),
    (-1.235, 0.05, None),
    (8.751, 0.26, (1.65, 21.4)),  # 10
    (4.499, 0.731, None),
    (-419.437, 0.591, (1.535, 55.7)),
    (2.143, 0.453, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.15, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.174, 6.4951e-02, -2.4331e-02, 1.2748e-02, -1.4163e-02, 4.8236e-03, -6.4703e-03, 0.0, 0.0),
    3: (3.0, -4.6606e-02, 9.6594e-02, -1.5251e-01, 5.6618e-02, 1.3157e-03, -3.3194e-03, 0.0, 0.0),
    4: (3.0, -1.9018e-02, 2.3359e-01, -4.9974e-01, 7.4706e-01, -8.0258e-01, 5.015e-01, -1.2631e-01, 0.0),
    5: (0.13826, 7.7704e-03, 1.4713e-01, -1.778e-01, 1.1828e-01, 2.0547e-02, -8.2819e-02, 4.12e-02, 0.0),
    6: (3.0, -1.2211e-01, 5.8374e-04, -2.4016e-02, 2.8379e-02, -3.8708e-02, 8.7265e-03, 0.0, 0.0),
    7: (3.0, -1.1769e-01, 3.3961e-03, -1.6015e-02, 4.8342e-03, -1.4248e-05, -4.4366e-04, 0.0, 0.0),
    8: (1.624, -2.4667e-02, 7.2907e-03, 2.9761e-02, -6.6339e-03, -5.1756e-04, -9.8183e-06, 0.0, 0.0),
    9: (-0.67322, 9.3151e-02, -8.6316e-02, 8.7766e-02, -2.7203e-02, 2.4342e-03, -4.5991e-05, 0.0, 0.0),
    10: (3.0, -5.1278e-02, -1.0995e-03, -7.8975e-03, 2.0088e-03, -2.7503e-05, 4.0035e-05, 0.0, 0.0),
    11: (-100.0, -3.0657e-02, -1.1315e-02, 8.4854e-04, 3.8353e-04, 2.0049e-05, 5.3461e-06, 0.0, 0.0),
    12: (3.0, -1.2915e-01, 6.578e-02, -3.901e-02, 1.4349e-02, -2.7392e-03, 2.5915e-04, -1.0696e-05, -1.5026e-07),
    13: (-6.8251, -7.2058e-02, 4.054e-02, -1.9183e-02, 6.0408e-03, -1.2265e-03, 1.5339e-04, -1.0697e-05, 3.1375e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235032B1/embodiment-7")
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
