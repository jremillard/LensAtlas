"""US9753247B2/embodiment-8: miniature camera lens, 4 elements, 4.08 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.08 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.456, 0.576, (1.544, 55.9)),  # 1
    (-9.492, -0.025, None),
    (INF, 0.705, None),  # 3: stop
    (-0.618, 0.314, (1.65, 21.4)),
    (-1.064, 0.101, None),  # 5
    (1.222, 0.517, (1.544, 55.9)),
    (2.728, 0.218, None),
    (-196.078, 0.613, (1.535, 55.7)),
    (-31.437, 1.5, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.534, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -5.549e-02, -4.4311e-02, -2.7711e-02, -6.3651e-02, 0.0, 0.0),
    2: (-3.5724, -1.393e-01, -8.6442e-02, 4.1343e-02, 2.3308e-03, 0.0, 0.0),
    4: (-2.9544, -4.6694e-01, 7.3405e-01, 2.701e-01, -6.1656e-01, 1.2522e-02, 6.4333e-04),
    5: (-0.92298, -2.9457e-02, 2.981e-01, 1.2669e-01, -1.4896e-01, -1.3754e-02, 4.6965e-03),
    6: (-10.0, 8.0993e-03, -4.2436e-03, 2.7266e-03, -3.9808e-04, -4.2901e-05, 0.0),
    7: (-6.9448, -1.2939e-02, 1.0595e-02, -4.3703e-03, 7.3595e-04, -9.2498e-05, 0.0),
    8: (-10.0, 5.8031e-02, -6.1571e-03, -1.323e-03, 5.4762e-04, -7.4937e-05, 0.0),
    9: (-10.0, 1.8161e-02, 7.9699e-04, 9.7079e-04, 1.0803e-05, -4.7852e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753247B2/embodiment-8")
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
