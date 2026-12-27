"""US8305697B1/embodiment-4: miniature camera lens, 5 elements, 4.32 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.32 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.29, None),  # 1: stop
    (1.55341, 0.603, (1.53, 55.8)),
    (-24.2562, 0.12, None),
    (-7.7691, 0.25, (1.633, 23.4)),
    (7.7596, 0.65, None),  # 5
    (-5.4753, 0.487, (1.607, 26.6)),
    (28.5714, 0.23, None),
    (-4.1899, 0.836, (1.535, 56.3)),
    (-0.96006, 0.443, None),
    (-2.3708, 0.659, (1.53, 55.8)),  # 10
    (2.3666, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.264, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.62638, 1.93777e-01, -1.19938e-01, 1.08844e-01, -7.40064e-02, 5.55787e-02, -3.41545e-02),
    3: (-50.0, -2.05969e-02, 7.87981e-02, -1.51717e-01, 1.75172e-01, -1.36886e-01, 3.95071e-02),
    4: (-68.8364, -4.80949e-02, 6.89891e-02, 1.24355e-01, -3.89041e-01, 3.61311e-01, -1.00794e-01),
    5: (-20.0, -2.74417e-02, 1.34861e-01, -2.29037e-01, 4.47172e-01, -5.13266e-01, 2.65741e-01),
    6: (-2.38568, -2.25965e-01, -7.42062e-02, 1.13668e-01, -6.2989e-02, 7.8116e-03, 0.0),
    7: (-17.1377, -1.5894e-01, -8.98736e-03, 7.00423e-02, -4.8823e-02, 1.48956e-02, 0.0),
    8: (7.12188, -6.896e-02, 1.48469e-01, -1.64819e-01, 1.31525e-01, -6.59902e-02, 1.39402e-02),
    9: (-2.69993, -1.07534e-01, 1.26062e-01, -7.16092e-02, 2.92352e-02, -1.03829e-02, 1.74298e-03),
    10: (-7.6784, 8.98978e-02, -5.02752e-02, 1.04597e-02, -4.93041e-04, -1.01146e-04, 1.03193e-05),
    11: (-14.3268, -1.42037e-02, 6.75081e-03, -3.99487e-03, 9.22328e-04, -9.66106e-05, 3.83217e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8305697B1/embodiment-4")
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
