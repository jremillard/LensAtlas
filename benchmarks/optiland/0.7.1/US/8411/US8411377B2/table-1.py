"""US8411377B2/table-1: miniature camera lens, 4 elements, 2.03 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.03 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.20482, 0.316, (1.544, 55.9)),  # 1
    (-7.7012, 0.03, None),
    (INF, 0.406, None),  # 3: stop
    (-3.0991, 0.395, (1.544, 55.9)),
    (-1.69968, 0.062, None),  # 5
    (-0.99811, 0.579, (1.544, 55.9)),
    (-0.65071, 0.04, None),
    (1.51931, 0.505, (1.634, 23.8)),
    (0.62124, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-41.7195, 3.30286e-01, -1.53066e+00, 3.325e+00, -1.15603e+01, 3.45202e+01, -4.94033e+01),
    2: (4.95425, -1.38321e-01, -8.76915e-01, 1.30514e-01, 2.69221e+01, -9.50759e+01, -5.08215e+01),
    4: (-1.0, -6.55216e-01, 1.00267e+00, -1.53705e+00, -3.62084e+01, 1.96119e+02, -3.61807e+02),
    5: (4.00157, 1.8401e-01, -9.96274e-01, 3.15867e+00, 2.66215e+00, -1.67218e+01, 9.4759e+00),
    6: (-13.0027, -5.45182e-01, 3.63034e+00, -1.74375e+01, 5.11838e+01, -7.57263e+01, 4.10274e+01),
    7: (-4.12575, -8.1996e-01, 1.97197e+00, -4.06373e+00, 3.98247e+00, -1.27573e+00, -2.04057e-02),
    8: (-0.22045, -6.1343e-01, 2.02104e-01, -8.11099e-02, -2.86991e-02, 1.31998e-01, -6.89114e-02),
    9: (-4.00694, -2.79288e-01, 2.26332e-01, -1.38354e-01, 5.05528e-02, -9.50226e-03, 5.73526e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8411377B2/table-1")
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
