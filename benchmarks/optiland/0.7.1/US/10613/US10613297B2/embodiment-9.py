"""US10613297B2/embodiment-9: miniature camera lens, 6 elements, 4.33 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.33 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.285, None),  # 1: stop
    (2.196, 0.613, (1.545, 56.1)),
    (-32.153, 0.15, None),
    (-25.27, 0.24, (1.65, 21.4)),
    (5.92, 0.384, None),  # 5
    (29.025, 0.55, (1.614, 26)),
    (32.847, 0.208, None),
    (-10.511, 0.85, (1.545, 56.1)),
    (-1.831, 0.356, None),
    (42.846, 0.547, (1.614, 26)),  # 10
    (4.603, 0.844, None),
    (13.741, 0.403, (1.534, 55.9)),
    (2.03, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.13, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.060265, -1.8998e-03, 7.8787e-03, -1.7396e-02, 1.4929e-02, -4.8744e-03, -1.5296e-03, 0.0),
    3: (-90.0, -1.3478e-02, -1.7023e-03, 9.045e-02, -1.8557e-01, 1.4084e-01, -4.0236e-02, 9.2204e-08),
    4: (-90.0, -5.0837e-02, 9.8624e-02, -2.7408e-02, -1.0768e-01, 1.1649e-01, -3.6571e-02, 0.0),
    5: (-89.806, -1.3082e-02, 4.5493e-02, -1.1779e-02, -7.3151e-02, 7.3135e-02, -2.3473e-02, 0.0),
    6: (84.369, -1.2799e-01, 1.2132e-01, -3.1826e-01, 4.5396e-01, -3.9166e-01, 1.7518e-01, -3.2052e-02),
    7: (-90.0, -1.2221e-01, 1.5318e-01, -2.2242e-01, 1.8258e-01, -8.7173e-02, 2.4575e-02, -3.0894e-03),
    8: (2.6067, -7.8321e-02, 1.4633e-01, -1.5934e-01, 8.5047e-02, -2.067e-02, 1.9179e-03, 0.0),
    9: (-0.82233, -5.8543e-03, 3.4823e-02, -2.469e-02, -2.0956e-03, 8.343e-03, -3.5527e-03, 5.3984e-04),
    10: (-22.546, -2.3444e-02, 2.2181e-02, -3.5138e-02, 1.7923e-02, -4.6441e-03, 4.865e-04, 0.0),
    11: (2.0564, -1.9068e-02, -6.4295e-03, -6.4893e-04, 1.4871e-03, -4.8409e-04, 6.6952e-05, -3.514e-06),
    12: (-5.3252, -1.1913e-01, 3.4715e-02, -9.1856e-03, 3.2726e-03, -8.1191e-04, 1.0113e-04, -4.9154e-06),
    13: (-0.56926, -1.3989e-01, 5.0531e-02, -1.5665e-02, 3.2686e-03, -4.2835e-04, 3.1103e-05, -9.5524e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10613297B2/embodiment-9")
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
