"""US9151931B1/embodiment-7: miniature camera lens, 5 elements, 3.97 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.97 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.276, None),  # 1: stop
    (1.649, 0.46, (1.544, 55.9)),
    (47.057, 0.246, None),
    (-100.0, 0.207, (1.64, 23.3)),
    (2.781, 0.269, None),  # 5
    (20.598, 1.319, (1.544, 55.9)),
    (-8.849, 0.257, None),
    (1.93, 0.421, (1.544, 55.9)),
    (19.95, 0.633, None),
    (-2.275, 0.35, (1.535, 55.7)),  # 10
    (3.897, 0.315, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.43736, -6.3412e-03, 9.454e-02, -3.3261e-01, 7.3947e-01, -8.8369e-01, 5.6974e-01, -1.4886e-01),
    3: (89.775, 2.289e-02, -1.6455e-02, 1.0292e-01, -1.2914e-01, -2.1946e-02, 1.5519e-01, -8.8257e-02),
    4: (-1.0, -6.0383e-02, 8.6433e-02, -5.108e-02, -1.2521e-01, -1.1528e-02, 2.8603e-01, -2.2465e-01),
    5: (-2.2375, -3.9894e-02, 1.3e-01, -8.2287e-02, -3.8064e-02, 6.4062e-02, -1.2977e-02, 3.8592e-03),
    6: (-35.36, -7.7502e-02, 9.3752e-02, -2.4226e-01, 4.0029e-01, -4.0597e-01, 2.111e-01, -4.1689e-02),
    7: (16.571, -2.455e-01, 1.5167e-01, -7.7398e-02, 8.8838e-03, 1.6974e-02, -1.0644e-02, 1.9803e-03),
    8: (-6.6261, -7.5921e-02, 5.1264e-02, -9.2446e-02, 6.3647e-02, -2.8994e-02, 7.6737e-03, -7.9009e-04),
    9: (45.341, 6.3285e-02, -2.1952e-02, -2.3263e-02, 1.9042e-02, -5.6827e-03, 7.8574e-04, -4.1968e-05),
    10: (-0.2137, -6.2972e-02, 5.2867e-02, 3.1575e-03, -7.7797e-03, 2.1882e-03, -2.6225e-04, 1.2078e-05),
    11: (-0.30642, -9.944e-02, 3.9455e-02, -1.0843e-02, 9.8141e-04, 1.6033e-04, -3.668e-05, 1.8701e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9151931B1/embodiment-7")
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
