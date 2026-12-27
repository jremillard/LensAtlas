"""US8780459B2/embodiment-1: wide-angle lens, 5 elements, 2.85 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.85 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.024, None),  # 1: stop
    (2.2, 0.55, (1.544, 55.9)),
    (-9.882, 0.129, None),
    (-5.9, 0.24, (1.64, 23.3)),
    (-4.792, 0.23, None),  # 5
    (-2.361, 0.25, (1.64, 23.3)),
    (-100.0, 0.14, None),
    (-1.956, 0.625, (1.544, 55.9)),
    (-0.67, 0.064, None),
    (1.465, 0.423, (1.544, 55.9)),  # 10
    (0.613, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.584, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-19.694, 1.8353e-01, -5.247e-01, 7.3535e-01, -7.291e-01, -7.6097e-01, -7.894e-02),
    3: (-1.0, -2.4292e-01, -5.3665e-01, 4.4554e-01, -8.4312e-01, 6.4492e-01, 1.4822e-01),
    4: (-1.0, -1.901e-01, -7.3047e-01, 6.9551e-02, -3.1647e-01, 1.4966e+00, 0.0),
    5: (-1.0, -5.184e-03, -4.9576e-01, 1.6392e-01, 2.9048e-01, -1.9659e-01, -3.0125e-01),
    6: (-15.997, -3.365e-01, -3.1143e-01, 7.0364e-01, -3.3789e-01, 6.3316e-02, 2.0449e-02),
    7: (-50.0, -7.3805e-02, -5.5897e-02, 1.0189e-01, -1.0439e-01, 2.8358e-02, 2.1654e-02),
    8: (1.9123, 2.8059e-01, 3.0451e-02, -2.8081e-01, 2.8123e-01, -1.18e-01, 0.0),
    9: (-2.9559, -2.3256e-01, 2.0238e-01, -1.1726e-01, 9.2478e-02, 3.9798e-03, -1.5792e-02),
    10: (-7.4726, -6.2968e-02, -1.128e-02, 8.721e-03, -9.1544e-04, -8.11e-05, 1.3513e-05),
    11: (-4.3674, -8.1288e-02, 2.4765e-02, -8.173e-03, 2.019e-03, -3.0828e-04, 2.0207e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780459B2/embodiment-1")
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
