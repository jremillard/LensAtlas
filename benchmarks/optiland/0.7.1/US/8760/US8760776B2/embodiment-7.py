"""US8760776B2/embodiment-7: miniature camera lens, 4 elements, 1.82 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.82 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (0.74348, 0.365, (1.544, 55.9)),
    (2.22685, 0.162, None),
    (-100.0, 0.2, (1.64, 23.3)),
    (4.1359, 0.146, None),  # 5
    (-2.65267, 0.418, (1.544, 55.9)),
    (-0.40438, 0.038, None),
    (100.0, 0.2, (1.544, 55.9)),
    (0.42523, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.224, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.41168, 1.98137e-01, 4.70461e-01, 1.22314e+00, 5.27564e+00, 0.0, 0.0, 0.0),
    3: (-0.355182, 1.99304e-01, 1.49672e+00, -8.7807e+00, 7.14576e+01, 0.0, 0.0, 0.0),
    4: (1.0, -2.32416e-01, -3.43927e+00, 6.5869e+00, 8.56721e+01, -2.20165e+02, 0.0, 0.0),
    5: (50.0, 1.99956e-01, -2.89399e+00, 5.22238e+00, 0.0, 0.0, 0.0, 0.0),
    6: (22.458, 6.69439e-01, -1.56748e+00, 4.54284e+01, -3.93548e+02, 1.62067e+03, -3.42478e+03, 2.8122e+03),
    7: (-4.22861, -6.52138e-01, 1.25802e+00, 1.79997e+01, -4.33713e+01, -3.15132e+01, 1.63717e+02, -1.20649e+02),
    8: (1.0, -1.91545e+00, 7.82245e+00, -1.80499e+01, 2.79175e+01, -2.76037e+01, 1.54821e+01, -3.72149e+00),
    9: (-7.3821, -1.23744e+00, 3.76923e+00, -8.56269e+00, 1.28034e+01, -1.21136e+01, 6.476e+00, -1.45981e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8760776B2/embodiment-7")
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
