"""US9329361B1/embodiment-5: miniature camera lens, 4 elements, 1.96 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.96 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.041, None),  # 1: stop
    (1.687, 0.443, (1.544, 55.9)),
    (-2.835, 0.242, None),
    (-1.361, 0.225, (1.641, 22.6)),
    (-5.501, 0.093, None),  # 5
    (-2.32, 0.516, (1.544, 55.9)),
    (-0.624, 0.03, None),
    (1.187, 0.369, (1.535, 55.7)),
    (0.514, 0.313, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (9.0927, -4.254e-01, -1.4805e+00, 1.3207e+01, -1.5499e+02, 6.8126e+02, -1.2385e+03),
    3: (8.6876, -5.1798e-01, 7.6398e-02, -1.2839e+00, 6.3185e-01, 4.8393e+00, -9.9423e+00),
    4: (2.6325, -9.4563e-01, 2.3547e+00, -3.3513e-01, 5.4777e+00, -1.6814e+01, 1.8969e+01),
    5: (-2.6193, -3.9125e-01, 7.4798e-01, -6.9831e-02, 6.6406e-02, -1.0032e+00, 1.141e+00),
    6: (6.0082, 7.9217e-01, -1.7182e+00, 1.631e+00, 1.0176e+00, -3.1213e+00, 2.4333e+00),
    7: (-4.0458, -3.5538e-01, 8.5775e-01, -1.1447e+00, 2.1408e-01, 1.2252e+00, -5.7671e-01),
    8: (-0.57212, -7.0994e-01, 3.4867e-01, 3.3745e-02, -4.6576e-01, 5.3921e-01, -2.1226e-01),
    9: (-4.2103, -2.5643e-01, 1.6656e-01, -9.3994e-02, 2.9158e-02, -2.1889e-03, -9.437e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9329361B1/embodiment-5")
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
