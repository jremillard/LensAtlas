"""US9835829B2/embodiment-3: miniature camera lens, 5 elements, 1.353 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.353 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.63375, 6.170876, (1.565, 58)),  # 1
    (13.16671, 7.280717, None),
    (51.25803, 3.299971, (1.535, 56.3)),
    (2.4926, 6.054966, None),
    (9.21507, 10.0, (1.65, 21.4)),  # 5
    (12.41776, 0.26997, None),
    (INF, 0.0, None),  # 7: stop
    (3.84092, 2.886463, (1.565, 58)),
    (-2.98276, 0.05, None),
    (83.58868, 3.093074, (1.65, 21.4)),  # 10
    (9.43212, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.765964, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.94756e-20, 2.53134e-37, 0.0, 0.0, 2.73003e-14, -6.66915e-16),
    2: (0.0, 4.68977e-05, -4.92765e-07, -3.49547e-09, -8.67461e-12, 4.03535e-13, -1.4572e-15),
    3: (9.969201, -6.15481e-04, 6.35197e-06, 7.53165e-08, -6.18924e-10, -2.34914e-09, 2.94267e-12),
    4: (-0.824227, 2.12823e-04, 2.12615e-06, 1.30474e-07, -7.98482e-10, -3.4124e-10, -5.3705e-13),
    5: (-2.43075, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (45.300665, 1.64567e-03, -1.98445e-04, 1.28754e-04, -1.21974e-05, 2.20435e-09, -4.23398e-13),
    8: (-0.797324, -1.60862e-03, 3.97482e-04, -2.22951e-04, 7.73063e-06, 9.20194e-18, -1.5656e-17),
    9: (0.0, 5.99395e-16, 4.47827e-24, 0.0, 0.0, -9.14115e-18, 8.2122e-18),
    10: (44.089874, -8.32874e-03, -5.53577e-04, -4.84292e-05, -2.32327e-05, -4.6166e-07, 1.03426e-08),
    11: (-0.224934, 1.82396e-03, -6.81997e-04, 4.79287e-05, 5.33395e-07, -3.37863e-07, 1.49915e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835829B2/embodiment-3")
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
