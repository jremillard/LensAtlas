"""US11841550B2/embodiment-2: miniature camera lens, 6 elements, 4.24 mm, f/2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 2.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.158, None),  # 1: stop
    (-2.258, 0.362, (1.669, 19.5)),
    (-2.646, 0.05, None),
    (-12.373, 0.777, (1.544, 56)),
    (-2.176, 0.07, None),  # 5
    (INF, 3.0, (1.517, 64.2)),
    (INF, 0.06, None),
    (-11.403, 0.244, (1.679, 18.4)),
    (5.773, 0.264, None),
    (100.0, 0.9, (1.544, 56)),  # 10
    (-2.831, 0.1, None),
    (INF, 0.0, None),
    (4.932, 0.717, (1.529, 45.4)),
    (15.476, 0.226, None),
    (1.388, 0.427, (1.544, 56)),  # 15
    (0.94, 0.77, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.172, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.9528, 5.2869e-02, -2.999e-01, 9.736e-01, -1.6956e+00, 1.5204e+00, -5.4153e-01, 0.0),
    3: (-2.7735, 4.3199e-02, -1.4586e-01, 2.4919e-01, -1.4412e-01, -2.7818e-02, 5.3747e-02, 0.0),
    4: (-15.219, -1.5678e-02, -2.0138e-01, 3.4801e-01, -2.9834e-01, 8.6987e-02, 1.1345e-02, 0.0),
    5: (1.5716, -9.0889e-03, 9.3024e-03, -2.0912e-02, 2.4729e-02, -1.4313e-02, 3.4058e-03, 0.0),
    8: (-50.0, 1.2411e-02, 3.0994e-03, -4.86e-06, -1.1679e-04, -1.5201e-05, 4.0862e-06, 0.0),
    9: (1.3725, 1.8229e-03, 2.6786e-03, 4.0338e-04, 1.1609e-05, -2.0121e-05, -6.3483e-06, 0.0),
    10: (-1.0, 2.3761e-02, -2.2344e-02, 1.4925e-02, -4.8454e-03, 9.385e-04, -8.3296e-05, 0.0),
    11: (-1.5043, 3.2358e-02, -3.0663e-02, 2.0591e-02, -7.8009e-03, 1.6023e-03, -1.2635e-04, 0.0),
    13: (1.9893, 1.7215e-02, -1.747e-02, 1.5491e-02, -6.6235e-03, 1.2516e-03, -8.686e-05, 0.0),
    14: (43.122, 8.9721e-03, -1.1945e-02, 1.3762e-02, -6.5331e-03, 1.234e-03, -8.0429e-05, 0.0),
    15: (-3.9592, 3.2468e-02, -9.3888e-02, 4.0096e-02, -6.198e-03, -3.9686e-04, 2.2195e-04, -1.7361e-05),
    16: (-2.5703, 7.1476e-02, -1.427e-01, 8.8349e-02, -3.0639e-02, 6.3595e-03, -7.3727e-04, 3.6451e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11841550B2/embodiment-2")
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
