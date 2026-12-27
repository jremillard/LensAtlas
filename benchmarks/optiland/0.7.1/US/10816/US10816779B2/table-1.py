"""US10816779B2/table-1: miniature camera lens, 4 elements, 0.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.8067, 0.2, (1.62, 60.5)),  # 1
    (0.4714, 0.5004, None),
    (0.6957, 0.5878, (1.73, 29)),
    (5.7042, 0.33, None),
    (INF, 0.03, None),  # 5: stop
    (INF, 0.2354, (1.73, 29)),
    (-8.1984, 0.057, None),
    (9.1994, 0.5719, (1.62, 60.5)),
    (-0.7455, 0.2467, None),
    (INF, 0.21, (1.52, 64.2)),  # 10
    (INF, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.2312, 4.6844e-02, -9.6299e-03, 1.2872e-03, -5.7e-05),
    2: (-0.8618, -9.2236e-01, 6.709e-01, -4.229e-01, 5.6774e-02),
    3: (-0.8704, -2.8428e-01, -4.0157e-01, 3.9469e-01, -1.1175e-01),
    4: (-0.5186, -1.742e-01, 1.9699e-01, -1.3978e-01, 3.1178e-02),
    7: (-10.4834, -7.5655e-01, 1.2502e+01, -4.6861e+01, 4.0085e+01),
    8: (0.0, -1.3701e+00, 7.0425e+00, -9.2735e+00, -9.6285e+00),
    9: (0.1132, 3.0943e-01, 2.6121e-01, -2.7029e+00, 7.0344e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10816779B2/table-1")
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
