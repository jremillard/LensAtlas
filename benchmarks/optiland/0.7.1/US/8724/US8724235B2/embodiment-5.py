"""US8724235B2/embodiment-5: miniature camera lens, 3 elements, 1.71 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.71 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.39343, 0.402, (1.544, 55.9)),  # 1
    (-1.60069, -0.048, None),
    (INF, 0.374, None),  # 3: stop
    (-0.32776, 0.233, (1.64, 23.3)),
    (-0.42059, 0.04, None),  # 5
    (1.72482, 0.48, (1.544, 55.9)),
    (1.44933, 0.2, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.147, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-30.6219, 8.68037e-01, -9.26242e+00, 3.15216e+01, -8.34567e+01, 0.0, 0.0),
    2: (0.0, -1.08757e+00, 1.6045e+00, -1.75517e+01, 6.85792e+01, 0.0, 0.0),
    4: (-1.56705, -1.19908e+00, 1.44074e+01, 4.23773e+01, -2.74531e+02, -3.92894e+01, 0.0),
    5: (-2.14534, -1.07927e+00, 8.62823e+00, 1.35041e+01, -5.65339e+01, -2.02685e+00, 0.0),
    6: (-26.388, 4.28386e-02, -1.39005e-01, 7.96876e-02, 4.82155e-02, -3.2329e-02, 0.0),
    7: (-34.5754, -3.77127e-01, 6.67e-01, -9.33889e-01, 7.30652e-01, -3.4859e-01, 8.67165e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724235B2/embodiment-5")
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
