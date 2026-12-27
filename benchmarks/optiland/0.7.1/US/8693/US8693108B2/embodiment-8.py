"""US8693108B2/embodiment-8: miniature camera lens, 5 elements, 3.01 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.01 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.073, None),  # 1: stop
    (1.491, 0.625, (1.544, 55.9)),
    (-9.607, 0.22, None),
    (-1.474, 0.24, (1.634, 23.8)),
    (-2.422, 0.203, None),  # 5
    (-4.782, 0.304, (1.544, 55.9)),
    (-5.95, 0.145, None),
    (-1.899, 0.508, (1.544, 55.9)),
    (-0.645, 0.119, None),
    (4.746, 0.348, (1.535, 56.3)),  # 10
    (0.648, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.498, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.329, 1.5649e-02, 7.8899e-02, -9.0832e-01, 2.5494e+00, -4.0862e+00, 1.3265e+00),
    3: (-1.0, -1.8941e-01, -3.2195e-01, 2.1071e-01, -1.3181e+00, 2.1947e+00, -1.1181e+00),
    4: (-0.53352, -1.9086e-02, -9.3214e-02, -1.0015e+00, 1.4345e+00, 7.3087e-01, -7.7428e-01),
    5: (-49.724, -7.0752e-02, 4.5719e-01, -6.7495e-01, -4.0657e-01, 1.7531e+00, -1.2295e+00),
    6: (-90.0, -1.5343e-01, 2.4201e-01, -1.6207e+00, 4.3013e+00, -7.1183e+00, 4.1885e+00),
    7: (19.191, -2.3866e-01, -3.8921e-01, 1.3195e+00, -1.7734e+00, 9.1418e-01, 2.5497e-02),
    8: (0.249, -1.0182e-01, -3.7933e-01, 5.1726e-01, 9.4882e-01, -1.4838e+00, 5.2399e-01),
    9: (-3.7665, -3.3653e-01, 5.0957e-01, -9.5316e-01, 1.407e+00, -9.0081e-01, 2.0148e-01),
    10: (-51.183, -2.2899e-01, 3.2536e-02, 8.9629e-02, -8.848e-02, 3.4609e-02, -4.7918e-03),
    11: (-5.4637, -2.0789e-01, 1.524e-01, -8.8899e-02, 3.2355e-02, -6.7533e-03, 5.974e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8693108B2/embodiment-8")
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
