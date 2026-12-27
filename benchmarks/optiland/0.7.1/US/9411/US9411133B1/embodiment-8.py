"""US9411133B1/embodiment-8: miniature camera lens, 5 elements, 4.92 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.92 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.36, None),  # 1: stop
    (1.603, 0.695, (1.544, 55.9)),
    (-10.368, 0.035, None),
    (7.128, 0.527, (1.639, 23.5)),
    (1.648, 0.491, None),  # 5
    (-100.0, 0.25, (1.544, 55.9)),
    (-8.162, 0.856, None),
    (-1.809, 0.301, (1.639, 23.5)),
    (-2.74, 0.045, None),
    (1.236, 0.4, (1.544, 55.9)),  # 10
    (1.11, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.38, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10253, -7.1393e-03, 2.8398e-02, -4.4376e-02, -3.4746e-02, 8.6725e-02, -4.1331e-02, 0.0),
    3: (-72.599, -5.0447e-02, 1.4433e-01, -8.6861e-02, -2.1151e-02, 4.1788e-02, -1.9505e-02, 0.0),
    4: (11.072, -1.2313e-01, 2.0471e-01, 3.3569e-02, -2.5376e-01, 1.9582e-01, -5.3158e-02, 0.0),
    5: (-4.1405, -3.6384e-02, 2.1781e-01, -2.4767e-01, 5.8509e-01, -6.4001e-01, 2.4702e-01, 0.0),
    6: (1.0, -2.4235e-01, 5.7736e-01, -1.7628e+00, 4.894e+00, -6.5984e+00, 4.2486e+00, -1.0814e+00),
    7: (-85.266, -1.4402e-01, 2.1785e-01, -1.4243e-01, 6.0477e-01, -6.2859e-01, 1.7921e-01, 0.0),
    8: (-55.479, -1.0539e-01, 1.4362e-01, -7.2195e-02, 3.5487e-02, -2.5351e-02, 1.0178e-02, -1.4649e-03),
    9: (-0.45864, 3.437e-02, -1.5383e-01, 2.8531e-01, -2.0132e-01, 6.9493e-02, -1.1651e-02, 7.3788e-04),
    10: (-18.517, -3.3564e-01, 9.5699e-02, 3.9945e-02, -2.4753e-02, 4.6732e-03, -3.7053e-04, 1.1138e-05),
    11: (-8.7647, -2.1543e-01, 1.1507e-01, -5.4818e-02, 2.141e-02, -5.6664e-03, 8.334e-04, -4.7748e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411133B1/embodiment-8")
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
