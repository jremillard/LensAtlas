"""US9784945B1/embodiment-1: wide-angle lens, 4 elements, 1.72 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.72 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.189, 0.292, (1.537, 55.9)),  # 1
    (1.567, 0.947, None),
    (INF, -0.002, None),  # 3: stop
    (1.882, 1.017, (1.537, 55.9)),
    (-1.585, 0.354, None),  # 5
    (-1.915, 0.279, (1.527, 55.7)),
    (-1.697, 0.199, None),
    (1.308, 0.382, (1.619, 23.3)),
    (1.193, 0.35, None),
    (INF, 0.7, (1.51, 64.2)),  # 10
    (INF, 0.482, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (14.719, 2.7111e-01, -2.848e-01, 2.4065e-01, -1.4643e-01, 4.9588e-02, -7.0754e-03),
    2: (-1.6404, 4.6264e-01, -2.3377e-02, -4.5955e-01, 1.5346e+00, -1.6211e+00, 4.8411e-01),
    4: (-35.473, 6.0916e-01, -2.5901e+00, 8.6677e+00, -1.885e+01, 1.6183e+01, 3.234e+00),
    5: (1.1243, 8.1047e-02, -2.6262e-01, 2.8416e-01, -2.8017e-01, 1.7362e-02, 7.4138e-02),
    6: (-0.64575, 4.3119e-01, -1.5086e+00, 2.8732e+00, -5.0596e+00, 5.3801e+00, -2.2292e+00),
    7: (-1.1913, 1.5543e-01, -6.8252e-01, 1.5848e+00, -2.8378e+00, 2.9997e+00, -1.1349e+00),
    8: (-0.71413, -4.311e-01, 1.2671e-01, -6.9714e-02, 9.6156e-02, -5.1282e-02, 9.0196e-03),
    9: (-0.64166, -3.7721e-01, 1.1708e-01, -3.3571e-03, -2.7787e-02, 1.2778e-02, -2.1047e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9784945B1/embodiment-1")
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
