"""US9958645B2/embodiment-3: miniature camera lens, 6 elements, 4.46 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.46 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.347, None),  # 1: stop
    (1.507, 0.591, (1.544, 55.9)),
    (7.372, 0.08, None),
    (8.293, 0.21, (1.639, 23.5)),
    (2.753, 0.263, None),  # 5
    (4.32, 0.356, (1.544, 55.9)),
    (12.146, 0.423, None),
    (-2.554, 0.35, (1.639, 23.5)),
    (-2.998, 0.175, None),
    (3.563, 0.352, (1.544, 55.9)),  # 10
    (3.9, 0.347, None),
    (3.671, 0.769, (1.544, 55.9)),
    (1.988, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.395, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.27965, 1.4242e-02, -5.3536e-02, 2.5431e-01, -5.3554e-01, 5.3484e-01, -2.1537e-01, 0.0),
    3: (-87.105, -1.9051e-01, 5.3763e-01, -8.8598e-01, 1.0339e+00, -8.0227e-01, 2.4811e-01, 0.0),
    4: (-52.562, -3.9458e-01, 1.3071e+00, -2.3096e+00, 2.7662e+00, -2.0252e+00, 6.3538e-01, 0.0),
    5: (-18.564, -1.6024e-01, 7.8615e-01, -1.2397e+00, 1.2933e+00, -7.6914e-01, 2.2149e-01, 0.0),
    6: (-70.348, -2.9428e-02, -1.679e-01, 5.8091e-01, -9.7426e-01, 8.1724e-01, -2.4175e-01, 0.0),
    7: (4.3154, -7.4295e-02, 9.0661e-02, -2.9079e-01, 5.9338e-01, -6.5192e-01, 3.4797e-01, -5.8205e-02),
    8: (1.7878, -6.8666e-03, 7.9803e-02, -1.6716e-01, 2.2559e-01, -1.5376e-01, 3.547e-02, 0.0),
    9: (-5.1109, -3.7404e-02, -4.405e-02, 8.4526e-02, -4.4972e-02, 1.046e-02, -1.0893e-03, 0.0),
    10: (-21.244, 9.7859e-02, -2.4488e-01, 1.9756e-01, -9.4145e-02, 2.1918e-02, -1.8599e-03, 0.0),
    11: (-32.495, 8.4751e-02, -1.6373e-01, 1.0495e-01, -4.006e-02, 7.8258e-03, -5.8641e-04, 0.0),
    12: (-1.103, -2.0039e-01, 5.9626e-02, -1.214e-02, 2.8e-03, -5.1121e-04, 4.9985e-05, -1.9212e-06),
    13: (-1.0468, -1.7482e-01, 7.0439e-02, -2.4761e-02, 6.0807e-03, -9.0281e-04, 7.0868e-05, -2.2352e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958645B2/embodiment-3")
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
