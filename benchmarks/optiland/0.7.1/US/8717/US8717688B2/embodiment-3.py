"""US8717688B2/embodiment-3: miniature camera lens, 5 elements, 3.14 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.14 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.302, 0.473, (1.544, 55.9)),
    (24.508, 0.208, None),
    (-1.283, 0.261, (1.64, 23.3)),
    (-2.913, 0.144, None),  # 5
    (1.596, 0.27, (1.544, 55.9)),
    (4.139, 0.445, None),
    (-1.177, 0.29, (1.544, 55.9)),
    (-1.71, 0.235, None),
    (1.337, 0.603, (1.535, 56.3)),  # 10
    (1.158, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.2487, 2.5561e-02, 1.7727e-01, -1.2128e+00, 2.8177e+00, -4.1364e+00, 1.3085e+00),
    3: (-1.0, -1.4051e-01, -2.9054e-01, 1.8364e-01, -1.3884e+00, 2.2386e+00, -1.105e+00),
    4: (-2.4615, 6.5273e-02, 6.6311e-02, -6.5962e-01, 9.8649e-01, 7.5277e-01, -7.0801e-01),
    5: (2.5583, 6.8599e-03, 6.2681e-01, -8.2213e-01, -3.1506e-02, 1.7639e+00, -1.2369e+00),
    6: (-6.9186, -2.274e-01, 4.1043e-01, -1.648e+00, 4.1271e+00, -7.1358e+00, 4.191e+00),
    7: (-13.772, -8.7926e-02, -3.6436e-01, 1.1751e+00, -1.8858e+00, 9.6918e-01, 5.0123e-02),
    8: (-1.4719, 3.0055e-03, -4.4625e-01, 5.14e-01, 9.5809e-01, -1.489e+00, 5.0814e-01),
    9: (-1.7548, -3.0964e-01, 5.5121e-01, -9.7942e-01, 1.3887e+00, -9.0353e-01, 2.0523e-01),
    10: (-11.298, -1.7523e-01, 1.0142e-04, 9.116e-02, -8.8926e-02, 3.4918e-02, -4.7031e-03),
    11: (-4.58, -1.7135e-01, 1.2917e-01, -8.3309e-02, 3.21e-02, -7.1278e-03, 6.9015e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-3")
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
