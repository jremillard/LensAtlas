"""US8432622B2/embodiment-7: wide-angle lens, 4 elements, 1.82 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.82 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.0, 1.0, (1.523, 51.5)),  # 1
    (1.86999, 0.282, None),
    (INF, 0.15, None),  # 3: stop
    (-20.0, 0.876, (1.535, 56.3)),
    (-0.75028, 0.15, None),  # 5
    (-3.6972, 0.4, (1.614, 25.6)),
    (1.93553, 0.206, None),
    (-11.0284, 1.2, (1.535, 56.3)),
    (-1.05961, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 6.87193e-02, -2.06158e-02, 5.54629e-03, 1.01782e-04, 0.0),
    2: (-10.9253, 5.58833e-01, -9.57665e-02, -1.84398e+00, 7.81177e+00, 0.0),
    4: (3.0, -9.65654e-02, 8.67531e-02, 2.32766e-01, -1.63577e-01, 0.0),
    5: (-1.82476, -9.96848e-02, 4.34267e-02, -2.76853e-01, 2.53834e-01, 0.0),
    6: (5.87987, -5.59726e-02, 5.95005e-02, 1.57063e-02, 7.38146e-04, -6.82394e-03),
    7: (-15.6701, -1.93859e-02, 1.4602e-02, -1.46441e-02, -3.83996e-03, 1.01789e-03),
    8: (-1.26325, 1.18729e-01, -3.63034e-02, -3.88525e-03, 1.74072e-03, -9.60298e-04),
    9: (-0.706256, 6.67775e-02, -1.88968e-02, 2.06241e-02, -1.37753e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8432622B2/embodiment-7")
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
