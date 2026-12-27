"""US12481131B2/embodiment-6: wide-angle lens, 9 elements, 3.91 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.91 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.52, 1.0, (1.618, 63.4)),  # 1
    (3.56, 2.438, None),
    (10.43, 1.22, (1.686, 18.4)),
    (15.62, 2.186, None),
    (-5.65, 1.311, (1.788, 47.4)),  # 5
    (-4.92, 0.339, None),
    (INF, -0.239, None),  # 7: stop
    (11.47, 2.447, (1.804, 46.5)),
    (-5.8, 0.005, (1.55, 43.9)),
    (-5.8, 0.6, (1.74, 28.3)),  # 10
    (22.83, 0.1, None),
    (6.59, 2.374, (1.747, 51)),
    (-12.0, 0.205, None),
    (INF, -0.047, None),
    (-43.55, 0.6, (1.68, 18.2)),  # 15
    (16.44, 0.936, None),
    (-219.06, 0.874, (1.66, 20.4)),
    (96.73, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.956, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (4.59657, 1.8005695e-03, 1.103096e-04, -1.6805418e-06, 2.1691017e-07, -1.7761588e-08, -9.5951656e-10),
    4: (23.3371, 3.3086094e-03, 1.4098352e-04, 1.6138762e-05, -3.1307476e-06, 5.1370487e-07, -5.0366701e-08),
    15: (-90.0, 2.8856936e-03, 1.1260069e-04, -9.5449206e-06, -6.8022927e-07, -3.9442026e-08, 0.0),
    16: (23.2069, -1.7257698e-04, 4.0986542e-04, -1.7580613e-05, 4.9063876e-06, -5.5524122e-07, 0.0),
    17: (90.0, -1.3792996e-02, 8.8510123e-05, 1.7005525e-04, 8.6198088e-06, -3.9043733e-06, 2.226177e-07),
    18: (-49.644, -6.4341308e-03, 6.3427783e-05, 2.2535889e-04, -2.4925293e-05, 1.0645735e-06, -1.6405314e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10, 7: 12, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12481131B2/embodiment-6")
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
