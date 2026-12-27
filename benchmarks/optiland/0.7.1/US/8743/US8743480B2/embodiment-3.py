"""US8743480B2/embodiment-3: wide-angle lens, 5 elements, 1.74 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.74 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.339, 0.536, (1.544, 55.9)),  # 1
    (-1.784, 0.312, None),
    (-2.552, 0.459, (1.544, 55.9)),
    (-2.247, -0.045, None),
    (INF, 0.145, None),  # 5: stop
    (41.021, 0.96, (1.544, 55.9)),
    (-0.811, 0.322, None),
    (-0.365, 0.257, (1.65, 21.4)),
    (-0.927, 0.108, None),
    (0.609, 0.523, (1.544, 55.9)),  # 10
    (1.353, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.334, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-17.867, 4.042e-02, -7.4473e-03, -1.838e-04, 1.4708e-03, -5.0119e-04, 6.143e-05, 0.0),
    2: (-14.319, 8.9781e-02, -8.3315e-02, 7.6879e-02, -4.2216e-02, 1.2715e-02, -1.4999e-03, 0.0),
    3: (-13.226, 1.9807e-01, -1.2968e+00, 3.9702e+00, -6.2798e+00, 3.9352e+00, 6.9211e-10, 0.0),
    4: (-20.0, -1.2426e-01, 1.1205e+00, -8.2112e+00, 1.7385e+01, 3.9568e+00, 1.6595e-09, 0.0),
    6: (-1.0, -9.2555e-02, 6.4755e-01, -1.1413e+01, 3.979e+01, -6.6614e+01, 5.6571e+01, 0.0),
    7: (-7.11122, -1.3189e+00, 3.0021e+00, -5.8405e+00, 6.0265e+00, -3.2228e+00, 8.4172e-01, 0.0),
    8: (-2.7786, -1.5732e+00, 6.4761e+00, -1.3283e+01, 1.5179e+01, -8.4341e+00, 1.5699e+00, 7.7459e-04),
    9: (-0.54558, -3.9675e-01, 2.475e+00, -3.7665e+00, 3.2984e+00, -1.5429e+00, 2.9261e-01, 0.0),
    10: (-5.7957, 3.2715e-02, -1.7802e-01, 1.8732e-01, -1.2695e-01, 4.9531e-02, -9.8246e-03, 4.912e-04),
    11: (-0.73014, -1.1791e-01, -9.5384e-02, 1.4286e-01, -9.6041e-02, 3.4245e-02, -6.3834e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743480B2/embodiment-3")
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
