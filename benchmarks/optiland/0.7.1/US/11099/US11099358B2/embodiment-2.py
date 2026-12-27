"""US11099358B2/embodiment-2: wide-angle lens, 6 elements, 2.21 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.21 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (-25.929, 0.229, (1.545, 56.1)),  # 1
    (3.998, 0.49, None),
    (INF, -0.01, None),  # 3: stop
    (4.12, 0.76, (1.547, 53.6)),
    (-1.397, 0.076, None),  # 5
    (2.866, 0.201, (1.673, 32.1)),
    (1.475, 0.242, None),
    (-80.902, 1.15, (1.545, 56.1)),
    (-1.045, 0.035, None),
    (38.31, 0.297, (1.639, 23.5)),  # 10
    (874.722, 0.189, None),
    (15.458, 0.42, (1.566, 37.4)),
    (1.043, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.29, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (90.0, 4.4927e-01, -3.9651e-01, 2.9186e-01, -7.0085e-03, -1.6043e-01, 5.8921e-02, 0.0, 0.0, 0.0),
    2: (14.79, 5.9803e-01, -6.257e-02, -1.2308e+00, 4.5491e+00, -4.6228e+00, 5.4787e-01, 0.0, 0.0, 0.0),
    4: (-14.515, 3.7485e-02, -3.139e-02, -2.2921e-01, -2.2022e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.14109, -6.1588e-02, 1.3974e-01, -5.9066e-01, 6.5918e-01, -5.3381e-01, -6.061e-08, 0.0, 0.0, 0.0),
    6: (-78.528, -3.066e-01, 6.5919e-01, -1.8792e+00, 2.9665e+00, -2.8573e+00, 1.2538e+00, -6.1403e-10, 0.0, 0.0),
    7: (-6.041, -3.6587e-01, 8.6775e-01, -1.6476e+00, 1.8887e+00, -1.2537e+00, 3.6812e-01, -2.686e-06, 0.0, 0.0),
    8: (-99.0, 8.4902e-02, -6.6936e-03, -1.359e-01, 2.4743e-01, -2.217e-01, 9.6388e-02, -1.6238e-02, 0.0, 0.0),
    9: (-0.74014, 1.2308e-01, 1.1958e-03, -1.8098e-01, 2.4823e-01, -1.5615e-01, 5.3485e-02, -7.64e-03, 0.0, 0.0),
    10: (20.0, -2.597e-01, 8.5808e-01, -2.0933e+00, 2.5892e+00, -1.8472e+00, 6.9984e-01, -1.072e-01, 0.0, 0.0),
    11: (-1.0, 1.5661e-02, 4.183e-01, -1.068e+00, 1.1953e+00, -7.5448e-01, 2.8399e-01, -6.3024e-02, 7.6023e-03, -3.842e-04),
    12: (8.8899, 7.2062e-02, -1.1533e-01, 8.7873e-03, 7.7721e-02, -5.8865e-02, 1.8577e-02, -2.756e-03, 1.5828e-04, 0.0),
    13: (-0.90473, -3.8445e-01, 2.868e-01, -2.1598e-01, 1.2283e-01, -4.5993e-02, 1.0806e-02, -1.5333e-03, 1.2022e-04, -4.0059e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099358B2/embodiment-2")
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
