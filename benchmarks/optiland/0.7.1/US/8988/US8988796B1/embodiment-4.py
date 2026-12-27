"""US8988796B1/embodiment-4: wide-angle lens, 4 elements, 1.15 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.15 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.999, 0.2, (1.544, 55.9)),  # 1
    (1.789, 0.021, None),
    (INF, 0.037, None),  # 3: stop
    (1.606, 0.471, (1.544, 55.9)),
    (-0.543, 0.184, None),  # 5
    (-0.207, 0.209, (1.634, 23.8)),
    (-0.393, 0.03, None),
    (0.747, 0.319, (1.535, 55.7)),
    (4.607, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.13, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-22.996, -2.1353e-01, -3.688e+00, 5.2789e+01, -6.4083e+02, 4.0983e+03, -1.4631e+04, 2.0715e+04),
    2: (34.247, -2.067e+00, -3.6063e+01, 6.9201e+02, -4.8238e+03, -1.6432e+05, 3.1882e+06, -1.7563e+07),
    4: (9.8701, -2.2221e+00, -8.7081e+00, 1.4888e+02, -8.2602e+03, 1.329e+05, -1.1481e+06, 3.7732e+06),
    5: (-0.42975, -6.3795e-01, -6.5092e+00, 4.6114e+01, -4.7532e+02, 3.0044e+03, -1.0679e+04, 1.3828e+04),
    6: (-1.0439, 4.2327e+00, -3.4551e+00, -1.0303e+02, 1.597e+03, -8.9315e+03, 2.3054e+04, -2.3558e+04),
    7: (-2.0056, -9.7476e-01, 1.0236e+01, -3.761e+01, 1.662e+02, -4.9093e+02, 6.8046e+02, -3.401e+02),
    8: (-0.64024, -8.3147e-01, 2.1761e+00, -4.8336e+00, 5.0397e+00, -4.1411e+00, 3.4069e+00, -1.6576e+00),
    9: (-3.3636, 1.0958e+00, -1.7086e+00, 1.3575e+00, -2.6285e+00, 4.3863e+00, -3.3963e+00, 9.5967e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8988796B1/embodiment-4")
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
