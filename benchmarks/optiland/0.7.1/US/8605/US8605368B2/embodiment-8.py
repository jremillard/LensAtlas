"""US8605368B2/embodiment-8: miniature camera lens, 5 elements, 2.18 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.18 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.144, None),  # 1: stop
    (0.965787, 0.326, (1.544, 55.9)),
    (4.961452, 0.167, None),
    (-2.166106, 0.163, (1.634, 23.8)),
    (-62.743544, 0.054, None),  # 5
    (2.298268, 0.222, (1.544, 55.9)),
    (4.951807, 0.251, None),
    (-1.688394, 0.476, (1.544, 55.9)),
    (-0.496978, 0.066, None),
    (3.648117, 0.271, (1.544, 55.9)),  # 10
    (0.519046, 0.36, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.369, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.207251, 6.13699e-02, 2.86124e-01, -1.69523e+00, 8.40476e+00, -1.73669e+01, -6.11284e+00),
    3: (-1.0, 9.25144e-02, -7.84402e-01, 2.93828e+00, -1.40005e+01, 7.80583e+00, -2.44214e+01),
    4: (-24.7849, 3.05431e-01, -8.00284e-01, -1.60644e+00, -3.16885e+00, -2.85301e+00, -9.47477e+00),
    5: (20.0, 5.39768e-01, -2.15247e-01, -1.00727e-01, -4.91047e-01, -4.39649e+00, 1.86141e+01),
    6: (-43.7315, -1.67592e-01, -2.22128e-01, -8.16566e-01, 4.57345e+00, -2.85999e+00, -1.73259e+00),
    7: (-1.0, -2.4097e-01, -1.12061e-01, -2.82276e-01, -4.77197e-01, -6.28703e-02, 3.62427e+00),
    8: (-1.0, 1.18162e-01, -1.80113e-02, 1.05923e-01, -9.01401e-01, -5.38317e-01, 1.77197e+00),
    9: (-4.01297, -6.30629e-01, 1.3248e+00, -2.19701e+00, 2.61826e+00, -1.28437e+00, 9.73221e-02),
    10: (-5.54448, -4.37007e-01, 4.40519e-02, 1.97481e-01, -1.60832e-01, 8.26401e-02, -2.00482e-02),
    11: (-5.96461, -2.73998e-01, 1.65988e-01, -1.00128e-01, 3.60458e-02, -8.52712e-03, 1.11965e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605368B2/embodiment-8")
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
