"""US8717688B2/embodiment-10: miniature camera lens, 5 elements, 3.23 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.23 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.242, 0.465, (1.544, 55.9)),  # 1
    (8.224, 0.03, None),
    (INF, 0.146, None),  # 3: stop
    (-2.607, 0.23, (1.64, 23.3)),
    (28.472, 0.193, None),  # 5
    (1.594, 0.383, (1.544, 55.9)),
    (4.834, 0.28, None),
    (-1.815, 0.458, (1.544, 55.9)),
    (-2.06, 0.255, None),
    (2.752, 0.776, (1.535, 56.3)),  # 10
    (1.325, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.156, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.6404, 6.1185e-02, 3.3692e-01, -1.5793e+00, 3.5503e+00, -4.0862e+00, 1.3279e+00),
    2: (-1.0, -9.6201e-02, 5.75e-02, -1.1216e-01, -1.2165e+00, 2.1859e+00, -1.1136e+00),
    4: (-0.54737, 7.6749e-03, 6.5308e-01, -1.4758e+00, 1.0215e+00, 7.2879e-01, -7.665e-01),
    5: (-27.564, -1.2412e-01, 1.1582e+00, -1.8586e+00, 8.9098e-01, 1.7509e+00, -1.2268e+00),
    6: (-8.0375, -1.7291e-01, 4.3501e-01, -1.8865e+00, 4.5985e+00, -7.1322e+00, 4.192e+00),
    7: (1.0, -1.1241e-01, -4.4549e-01, 1.0626e+00, -1.6281e+00, 1.1385e+00, -2.4882e-01),
    8: (-0.61249, -3.3807e-02, -4.4535e-01, 5.1335e-01, 9.6866e-01, -1.4748e+00, 5.119e-01),
    9: (-0.82024, -3.8823e-01, 5.8986e-01, -9.583e-01, 1.381e+00, -9.082e-01, 2.0261e-01),
    10: (-43.61, -4.5796e-01, 1.7899e-01, 7.8678e-02, -1.1402e-01, 1.9956e-02, -1.7193e-03),
    11: (-4.8186, -2.2019e-01, 1.6443e-01, -9.1522e-02, 3.1905e-02, -6.6599e-03, 6.1067e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-10")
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
