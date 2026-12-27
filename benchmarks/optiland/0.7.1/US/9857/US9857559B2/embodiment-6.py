"""US9857559B2/embodiment-6: miniature camera lens, 6 elements, 5.15 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.15 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.336, None),  # 1: stop
    (1.644, 0.634, (1.53, 55.8)),
    (-34.117, 0.057, None),
    (-64.185, 0.23, (1.614, 25.6)),
    (3.188, 0.315, None),  # 5
    (4.626, 0.503, (1.53, 55.8)),
    (10.109, 0.703, None),
    (-2.203, 0.352, (1.65, 21.4)),
    (-2.397, 0.02, None),
    (1.806, 0.391, (1.53, 55.8)),  # 10
    (1.712, 0.891, None),
    (-1.837, 0.33, (1.53, 55.8)),
    (-3.854, 0.3, None),
    (INF, 0.26, (1.517, 64.2)),
    (INF, 0.315, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.12654, -2.4927e-03, -1.8464e-02, 4.5709e-02, -8.714e-02, 7.6571e-02, -3.355e-02),
    3: (-1.0, -8.6248e-02, 1.3957e-01, -4.7487e-02, -1.6203e-01, 1.8948e-01, -6.6977e-02),
    4: (-50.0, -1.7159e-01, 3.616e-01, -2.9257e-01, 2.7957e-04, 1.6079e-01, -6.8773e-02),
    5: (-19.659, -6.9235e-02, 2.2052e-01, -1.9288e-01, 7.5139e-02, 3.7867e-02, -9.7848e-03),
    6: (-10.0, -1.1597e-01, 1.1107e-02, -6.7357e-03, 4.2751e-02, -5.9113e-02, 4.2349e-02),
    7: (-28.463, -7.1597e-02, -4.8755e-02, 2.4864e-02, 1.5568e-03, -1.5567e-02, 9.6223e-03),
    8: (-0.70155, 2.2368e-01, -4.6445e-01, 4.5149e-01, -3.6106e-01, 1.3584e-01, -1.7714e-02),
    9: (0.51647, 1.0506e-01, -1.7474e-01, 1.3238e-01, -8.628e-02, 2.9434e-02, -2.7244e-03),
    10: (-6.771, -2.1298e-01, 8.5405e-02, -4.0498e-02, 1.5625e-02, -5.4203e-03, -7.2865e-04),
    11: (-7.6443, -8.8842e-02, 9.3693e-03, 3.1194e-02, -1.9359e-02, 4.4252e-03, -2.9371e-04),
    12: (-2.9201, -6.0816e-02, 2.2988e-02, -1.5438e-03, 2.2878e-04, 4.4273e-05, 4.4629e-07),
    13: (0.33329, -4.1518e-02, 1.4491e-02, -4.0663e-03, 1.0786e-04, -1.6217e-05, 7.5068e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857559B2/embodiment-6")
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
