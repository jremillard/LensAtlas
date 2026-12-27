"""US8982483B2/embodiment-7: miniature camera lens, 4 elements, 3.87 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.87 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.83306, 0.469, (1.544, 55.9)),  # 1
    (-8.4836, -0.002, None),
    (INF, 0.201, None),  # 3: stop
    (-2.83162, 0.273, (1.64, 23.3)),
    (-11.9589, 0.973, None),  # 5
    (18.6247, 1.021, (1.53, 55.8)),
    (-1.08908, 0.341, None),
    (-0.81176, 0.325, (1.53, 55.8)),
    (-16.0411, 0.5, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.46177, 3.62995e-03, -2.598e-02, -1.02655e-02, -3.51406e-02, -1.02209e-01),
    2: (34.6612, -1.74871e-02, -6.32788e-02, -6.02635e-02, 1.74141e-02, -7.19969e-03),
    4: (3.63166, 1.65721e-01, -4.06903e-02, -1.94399e-01, 2.50276e-01, 1.26896e-06),
    5: (139.508, 1.85233e-01, -7.91308e-02, 2.06423e-02, 2.0735e-02, 8.77957e-03),
    6: (-1.01933, -7.17046e-02, 6.65184e-03, 4.34022e-03, -4.32816e-03, -7.86337e-04),
    7: (-0.908151, 1.96214e-02, -2.11869e-02, 2.68914e-02, -8.23457e-03, 1.44737e-03),
    8: (-1.21844, 6.75304e-02, -1.44937e-02, 7.19694e-03, -7.59403e-04, -6.23058e-05),
    9: (-1.0, 1.31295e-02, -9.84644e-03, 1.04724e-03, -5.31026e-05, 3.334e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8982483B2/embodiment-7")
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
