"""US9958641B2/embodiment-4: miniature camera lens, 4 elements, 3.888 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.888 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.670019454, 7.998, (1.565, 54.5)),  # 1
    (1.746917987, 12.581, None),
    (INF, -0.616, None),  # 3: stop
    (3.930042884, 2.074, (1.565, 58)),
    (-11.69551685, 0.989, None),  # 5
    (-16.52238717, 0.801, (1.661, 20.4)),
    (7.245785897, 0.05, None),
    (4.334011471, 3.965, (1.565, 58)),
    (-2.405817816, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),  # 10
    (INF, 0.598, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.644918, 1.500548e-04, -4.596455e-07, 1.051643e-07, -8.993803e-10),
    2: (-0.7705157, 2.513122e-04, 6.215427e-04, -4.37229e-05, 1.116177e-06),
    4: (-0.6016311, 8.955844e-04, 6.654743e-05, 1.092904e-05, -1.527249e-06),
    5: (-24.88488, -1.438135e-03, 4.294092e-05, 2.916946e-06, -1.310421e-06),
    6: (-35.86288, 2.660797e-03, -2.258218e-03, 2.101585e-05, 1.68281e-05),
    7: (4.53635, 9.585163e-03, -1.647093e-03, -2.627373e-05, 1.541524e-05),
    8: (-2.353731, 1.826377e-04, 2.387347e-04, -7.886019e-05, 4.097602e-06),
    9: (-3.782837, -5.825593e-03, 2.516191e-04, 2.542939e-05, -3.477041e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958641B2/embodiment-4")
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
