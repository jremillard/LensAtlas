"""US8582219B2/table-7: miniature camera lens, 3 elements, 3.86 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.86 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2, None),  # 1: stop
    (-75.5858, 1.25, (1.544, 55.9)),
    (-1.50238, 0.857, None),
    (-0.66929, 0.544, (1.634, 23.8)),
    (-1.57834, 0.05, None),  # 5
    (1.38201, 1.299, (1.514, 56.8)),
    (4.9711, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.881, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -6.99528e-02, -2.16016e-02, -4.80939e-02, 4.96613e-02, -4.59866e-02, 1.1672e-02, 0.0),
    3: (-0.706053, -3.09215e-02, 5.72119e-03, -1.48856e-02, 6.9134e-03, 1.11498e-03, -3.63634e-03, 1.10122e-03),
    4: (-2.20796, 3.13624e-02, 3.78895e-02, -1.68353e-02, 4.29283e-03, -5.95534e-04, 2.60397e-05, -2.83545e-07),
    5: (-3.84662, -9.18698e-04, 3.22287e-02, -9.25653e-03, -7.72659e-04, 1.12224e-03, -1.78369e-04, 3.27561e-07),
    6: (-6.2074, 2.33477e-02, -6.22117e-03, -1.33701e-04, 2.54401e-04, -6.16812e-05, 1.2345e-05, -2.38161e-06),
    7: (2.85888, 2.4146e-02, -6.97905e-03, 4.97141e-05, -1.28197e-04, 1.31985e-04, -3.44305e-05, 2.77393e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8582219B2/table-7")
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
