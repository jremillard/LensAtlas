"""US9753247B2/embodiment-1: miniature camera lens, 4 elements, 3.29 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.29 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.827, 0.42, (1.544, 55.9)),  # 1
    (-14.183, 0.05, None),
    (INF, 0.772, None),  # 3: stop
    (-0.563, 0.3, (1.65, 21.4)),
    (-0.978, 0.05, None),  # 5
    (1.341, 0.665, (1.544, 55.9)),
    (18.822, 0.391, None),
    (-26.455, 0.762, (1.544, 55.9)),
    (4.879, 0.45, None),
    (INF, 0.353, (1.517, 64.2)),  # 10
    (INF, 0.186, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.4349, -4.8999e-02, -9.6766e-02, -1.0013e-01, -1.8964e-01, 0.0, 0.0, 0.0),
    2: (-49.676, -1.3794e-01, -1.3321e-01, -1.3062e-01, 1.746e-01, 0.0, 0.0, 0.0),
    4: (-2.8619, -4.341e-01, 4.3635e-01, 1.9712e+00, -1.6552e+00, -5.6713e+00, 6.8558e+00, 4.4716e-02),
    5: (-1.1841, 1.2647e-02, 2.2574e-01, 2.5592e-01, 8.5356e-02, -3.2475e-01, -3.6369e-01, 4.0686e-01),
    6: (-13.652, 1.6924e-02, 4.0959e-03, -2.6179e-03, -4.0356e-04, 2.6901e-04, 1.1454e-04, -5.2767e-05),
    7: (0.066366, -1.139e-03, 4.1976e-03, 2.5558e-04, -5.6569e-05, -5.7465e-05, -2.2894e-05, -2.7941e-06),
    8: (50.0, -1.294e-02, 1.0384e-02, 1.0794e-03, -1.5201e-04, -8.3774e-05, -1.5488e-05, 5.0178e-06),
    9: (0.23606, -5.49e-02, 1.0027e-02, -7.9585e-04, 6.8378e-05, 6.7903e-05, 1.2106e-05, -4.716e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753247B2/embodiment-1")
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
