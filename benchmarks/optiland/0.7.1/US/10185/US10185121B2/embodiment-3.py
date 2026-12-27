"""US10185121B2/embodiment-3: miniature camera lens, 4 elements, 1.061 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 1.061 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.305767779, 0.201, (1.642, 22.455)),  # 1
    (1.329560284, 0.045, None),
    (INF, 0.023, None),  # 3: stop
    (1.054812356, 0.397, (1.535, 56.27)),
    (-0.602811678, 0.088, None),  # 5
    (-0.224834837, 0.184, (1.642, 22.455)),
    (-0.496338672, 0.023, None),
    (0.419632545, 0.318, (1.545, 55.961)),
    (0.899069567, 0.13, None),
    (INF, 0.21, (1.517, 64.13)),  # 10
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (9.0396, -2.445908e-01, -2.177422e+01, 3.570553e+02, -3.269838e+03, 1.167679e+04, 7.843112e+02, -9.156297e+04, 0.0, 0.0),
    2: (3.482298, 1.35577e+00, -2.266517e+02, 1.097644e+04, -3.085488e+05, 4.933507e+06, -4.193341e+07, 1.465722e+08, 0.0, 0.0),
    4: (-32.4347, 6.288692e-01, 2.716222e+01, -2.225966e+03, 7.139662e+04, -2.001435e+06, 3.646801e+07, -3.517309e+08, 1.332454e+09, 0.0),
    5: (-1.764073, -2.600216e+00, -2.775878e+01, -6.328229e+02, 3.032845e+04, -4.316405e+05, 3.083394e+06, -1.14662e+07, 1.747793e+07, 0.0),
    6: (-2.874068, -5.320507e+00, -1.269582e+02, 3.55545e+03, -2.686599e+04, 1.927868e+04, 8.274801e+05, -4.580403e+06, 7.909345e+06, 0.0),
    7: (-0.9344585, 2.740511e+00, -1.093943e+02, 1.537909e+03, -8.48305e+03, 1.224857e+04, 7.551053e+04, -3.517635e+05, 4.406928e+05, 0.0),
    8: (-6.238851, 3.242788e+00, -8.860837e+01, 1.015555e+03, -7.215255e+03, 3.228479e+04, -8.71945e+04, 1.218976e+05, -4.029357e+04, -6.02627e+04),
    9: (-1.143021, 2.78181e+00, -5.416421e+01, 4.267513e+02, -2.104609e+03, 6.773759e+03, -1.415336e+04, 1.843824e+04, -1.357607e+04, 4.30583e+03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185121B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
