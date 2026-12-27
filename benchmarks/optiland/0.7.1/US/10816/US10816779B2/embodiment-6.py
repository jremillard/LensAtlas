"""US10816779B2/embodiment-6: miniature camera lens, 4 elements, 0.65 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.65 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.6117, 0.2, (1.62, 60.5)),  # 1
    (0.4687, 0.502, None),
    (0.6956, 0.5943, (1.73, 29)),
    (4.7763, 0.3333, None),
    (INF, 0.03, None),  # 5: stop
    (43.0572, 0.2372, (1.73, 29)),
    (-10.9193, 0.0557, None),
    (7.0897, 0.5349, (1.62, 60.5)),
    (-0.7361, 0.2435, None),
    (INF, 0.21, (1.52, 64.2)),  # 10
    (INF, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.0000000000000021259, 4.7397e-02, -1.0056e-02, 1.4271e-03, -7.2624e-05, 0.0),
    2: (-0.8634, -9.2742e-01, 7.0425e-01, -4.7675e-01, 7.8567e-02, 0.0),
    3: (-0.8702, -2.8921e-01, -3.4703e-01, 3.0841e-01, -7.2107e-02, 0.0),
    4: (-3.1433, -1.9191e-01, 2.5841e-01, -2.4593e-01, 9.1735e-02, 0.0),
    6: (-10.0, -2.6681e-01, 1.3666e+00, -5.4627e+01, 4.919e+02, -1.5904e-12),
    7: (-0.00000000000011898, -8.5171e-01, 9.4886e+00, -3.0552e+01, 2.6412e+01, 0.0),
    8: (-0.0000000000000019189, -1.3381e+00, 5.333e+00, 2.0469e-01, -2.211e+01, 0.0),
    9: (0.1245, 3.2926e-01, 4.8221e-01, -4.2387e+00, 1.124e+01, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10816779B2/embodiment-6")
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
