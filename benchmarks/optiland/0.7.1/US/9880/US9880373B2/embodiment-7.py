"""US9880373B2/embodiment-7: miniature camera lens, 5 elements, 5.51 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.51 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.331, None),  # 1: stop
    (1.589, 1.058, (1.53, 55.8)),
    (-16.975, 0.159, None),
    (-4.094, 0.3, (1.65, 21.5)),
    (124.255, 0.14, None),  # 5
    (-6.082, 0.32, (1.65, 21.5)),
    (-6.028, 0.464, None),
    (-7.503, 1.358, (1.544, 56)),
    (5.007, 0.126, None),
    (4.99, 0.844, (1.639, 23.5)),  # 10
    (4.905, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.593, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5768, 4.6815e-02, 1.0628e-02, -1.4105e-02, 1.6501e-02, -7.5722e-03, 0.0, 0.0),
    3: (-90.0, 4.9211e-02, -4.9534e-02, -7.2989e-02, 6.7737e-02, 4.5001e-03, 0.0, 0.0),
    4: (-31.153, 7.6639e-02, -2.9895e-01, 3.971e-01, -6.2028e-01, 6.7615e-01, -2.6225e-01, 0.0),
    5: (10.0, 4.4098e-02, -4.4876e-01, 1.59e-01, 4.3976e-01, -5.2115e-01, 1.8081e-01, 0.0),
    6: (-0.005949, -7.896e-02, 4.5626e-02, -1.222e+00, 3.4445e+00, -3.7655e+00, 1.4062e+00, 3.6434e-02),
    7: (-2.295, 1.7914e-02, 1.2165e-01, -4.9961e-01, 1.6483e+00, -2.0566e+00, 1.0427e+00, -1.6147e-01),
    8: (-2.5657, -3.1312e-02, 4.9432e-03, -6.7826e-02, 1.45e-01, -1.1838e-01, 4.2405e-02, -5.5378e-03),
    9: (-49.332, 1.6265e-02, -4.4706e-02, 2.8393e-02, -9.5933e-03, 1.7988e-03, -1.8742e-04, 8.7185e-06),
    10: (-1.3963, -5.8969e-02, -1.3382e-02, 2.1793e-02, -8.8066e-03, 1.7182e-03, -1.6231e-04, 5.8545e-06),
    11: (-0.000000022224, -5.5262e-02, 3.1679e-04, 5.6125e-03, -1.9959e-03, 3.1598e-04, -2.2685e-05, 5.668e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9880373B2/embodiment-7")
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
