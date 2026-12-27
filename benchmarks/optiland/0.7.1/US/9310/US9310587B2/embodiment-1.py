"""US9310587B2/embodiment-1: miniature camera lens, 5 elements, 3.39 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.39 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-18.451, 0.345, (1.544, 55.9)),  # 1
    (-2.223, -0.018, None),
    (INF, 0.048, None),  # 3: stop
    (1.822, 0.342, (1.64, 23.3)),
    (1.197, 0.263, None),  # 5
    (6.136, 0.922, (1.544, 55.9)),
    (-1.799, 0.41, None),
    (-0.633, 0.23, (1.64, 23.3)),
    (-0.886, 0.229, None),
    (2.143, 1.0, (1.535, 55.7)),  # 10
    (1.703, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.337, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 2.835e-02, 4.0263e-02, -3.8926e-01, 1.047e+00, -1.4046e+00, 9.4956e-01, -2.58e-01),
    2: (-19.595, -8.2446e-04, -1.024e-04, -3.7508e-02, 2.3354e-01, -5.5348e-01, 5.8908e-01, -2.3913e-01),
    4: (-19.989, 2.6348e-01, -8.1931e-01, 1.9088e+00, -3.4557e+00, 4.0439e+00, -2.6931e+00, 7.4682e-01),
    5: (-6.3153, 5.399e-03, 6.1102e-03, -4.5248e-02, -1.7014e-01, 3.8664e-01, -3.4112e-01, 1.1747e-01),
    6: (4.8729, -3.1271e-02, 1.5797e-01, -5.2676e-01, 1.1409e+00, -1.4294e+00, 8.8882e-01, -2.082e-01),
    7: (-10.152, -1.8646e-01, 2.0614e-01, -2.9576e-01, 2.9943e-01, -1.1976e-01, -4.2624e-02, 3.2875e-02),
    8: (-2.4895, 1.812e-01, -6.3288e-01, 1.224e+00, -1.2302e+00, 7.5471e-01, -2.9772e-01, 5.5956e-02),
    9: (-3.3897, 5.8411e-02, -2.0596e-01, 3.5535e-01, -2.1118e-01, 5.5527e-02, -8.9082e-03, 1.5824e-03),
    10: (-3.2142, -2.4197e-01, 1.38e-01, -8.4015e-02, 3.8567e-02, -1.1303e-02, 1.9258e-03, -1.3574e-04),
    11: (-10.978, -4.5223e-03, -2.7277e-02, 1.6375e-02, -5.3116e-03, 9.6916e-04, -9.4127e-05, 3.7347e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9310587B2/embodiment-1")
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
