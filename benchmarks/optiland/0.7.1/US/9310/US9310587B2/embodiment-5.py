"""US9310587B2/embodiment-5: wide-angle lens, 5 elements, 2.32 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.32 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.04, None),  # 1: stop
    (-314.504, 0.353, (1.544, 55.9)),
    (-1.676, 0.05, None),
    (2.027, 0.242, (1.65, 21.5)),
    (1.38, 0.21, None),  # 5
    (-22.925, 0.644, (1.544, 55.9)),
    (-1.419, 0.1, None),
    (-0.533, 0.25, (1.65, 21.5)),
    (-0.758, 0.077, None),
    (0.999, 0.654, (1.544, 55.9)),  # 10
    (0.963, 0.6, None),
    (INF, 0.145, (1.514, 56.8)),
    (INF, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -1.5658e-01, -4.7768e-02, -1.2326e+00, 2.3944e+00, -7.5141e-01, -3.5348e+00, -1.2186e+01),
    3: (-14.007, -3.2929e-01, -1.6652e-01, 3.428e-01, -6.6623e-01, -6.8155e+00, 3.5099e+01, -4.4635e+01),
    4: (-45.45, 5.2199e-01, -2.7267e+00, 7.4478e+00, -1.6886e+01, 2.6116e+01, -2.1301e+01, 6.121e+00),
    5: (-12.791, 2.3991e-01, -5.5259e-01, -8.5169e-02, -2.1113e-01, 2.6348e+00, -4.1745e+00, 1.9795e+00),
    6: (0.0, -1.8354e-01, 6.8784e-01, -1.9305e+00, 5.0387e+00, -9.5425e+00, 8.9411e+00, -3.0305e+00),
    7: (-0.27956, -1.7546e-01, 6.0279e-01, -1.249e+00, 1.3407e+00, -5.9901e-01, -2.4864e-01, 3.1462e-01),
    8: (-1.9254, 8.785e-01, -1.9482e+00, 3.9172e+00, -5.7105e+00, 5.314e+00, -2.8167e+00, 6.4394e-01),
    9: (-1.806, 5.4632e-01, -7.7686e-01, 1.1073e+00, -9.2314e-01, 4.3948e-01, -1.0135e-01, 3.6198e-03),
    10: (-3.5312, -2.1565e-01, 9.3929e-02, -1.338e-01, 1.6184e-01, -1.0241e-01, 3.2958e-02, -4.3239e-03),
    11: (-3.2924, -9.2882e-02, -1.4243e-02, 3.5061e-02, -2.0554e-02, 6.0594e-03, -9.3056e-04, 5.8258e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9310587B2/embodiment-5")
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
