"""US8736984B1/embodiment-6: miniature camera lens, 5 elements, 2.4 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.4 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.043, None),  # 1: stop
    (1.117, 0.516, (1.535, 55.7)),
    (105.583, 0.111, None),
    (4.851, 0.2, (1.634, 23.8)),
    (1.414, 0.19, None),  # 5
    (-4.164, 0.269, (1.535, 55.7)),
    (-0.771, 0.094, None),
    (-0.488, 0.23, (1.634, 23.8)),
    (-0.651, 0.03, None),
    (1.115, 0.431, (1.535, 55.7)),  # 10
    (0.665, 0.406, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.386, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.17054, -4.838e-02, 1.4494e-01, -2.2044e+00, 6.2801e+00, -8.8733e+00, -7.831e+00, 0.0),
    3: (50.0, -4.8943e-01, -5.0622e-01, -6.8739e-01, 1.0068e+00, 2.6806e+00, -6.1756e+00, 0.0),
    4: (-22.068, -1.1033e+00, -8.5134e-01, 5.1565e-01, -6.8162e-01, 3.0547e+01, -3.8423e+01, 0.0),
    5: (-6.9482, -3.1171e-01, -5.4968e-01, -3.5896e-01, 8.6168e+00, -3.1964e+01, 3.7944e+01, -1.8482e+01),
    6: (-18.885, -1.6223e-02, -1.0249e+00, 6.2046e+00, -7.1275e+00, -1.9058e+01, 3.6872e+01, 0.0),
    7: (-4.2636, 1.4572e-01, -4.624e-01, 3.5115e+00, -4.4962e+00, 5.2491e+00, -5.5174e+00, 1.5195e+01),
    8: (-4.3834, 9.1175e-01, -9.7392e-01, 3.9499e+00, -1.7933e+01, 3.816e+01, -3.9044e+01, -3.3764e-01),
    9: (-4.6331, -1.1822e-01, 2.1791e+00, -5.3415e+00, 8.6308e+00, -8.5135e+00, 3.7306e+00, -6.7876e-01),
    10: (-7.131, -1.4359e+00, 3.8704e+00, -7.8978e+00, 1.0973e+01, -8.9475e+00, 3.8502e+00, 0.0),
    11: (-5.273, -6.3299e-01, 1.2363e+00, -1.968e+00, 2.0604e+00, -1.3329e+00, 4.7719e-01, -7.1456e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736984B1/embodiment-6")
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
