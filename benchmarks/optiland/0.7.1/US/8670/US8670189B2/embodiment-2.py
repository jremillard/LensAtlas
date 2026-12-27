"""US8670189B2/embodiment-2: miniature camera lens, 4 elements, 2.8 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.8 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.43452, 0.408, (1.544, 55.9)),  # 1
    (14.3732, 0.04, None),
    (INF, 0.549, None),  # 3: stop
    (-0.77435, 0.25, (1.634, 23.8)),
    (-1.33071, 0.05, None),  # 5
    (6.8315, 0.701, (1.544, 55.9)),
    (-1.06051, 0.05, None),
    (1.32263, 0.25, (1.634, 23.8)),
    (0.6957, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.509, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.875137, -3.09101e-03, -1.01472e-01, -2.92796e-02, 5.07425e-02, -1.81319e+00, 1.77171e+00, 0.0),
    2: (-1.0, -1.30466e-01, -1.09584e-01, -3.80604e-01, -5.98388e-01, 2.50729e+00, -1.00518e-02, 0.0),
    4: (-0.849115, -2.42867e-01, 4.32416e-01, -1.52982e+00, 1.26593e+01, -1.9035e+01, 9.6469e-01, 3.14657e+00),
    5: (0.836011, -2.87889e-01, 5.905e-01, 2.01908e-01, 1.63812e-01, 4.66664e-01, 3.72484e-01, -1.54695e+00),
    6: (-20.0, -3.19578e-02, 1.33601e-02, -3.50339e-02, 9.83784e-04, 1.44711e-02, 8.09893e-03, -6.3657e-03),
    7: (-13.0563, 1.88345e-01, -2.43363e-01, 7.31739e-02, 1.91055e-02, -1.26466e-02, -5.84045e-03, 3.61461e-03),
    8: (-3.79703, -1.98719e-01, 3.74569e-02, -1.54141e-02, -7.6081e-03, -9.01375e-04, 2.81641e-04, 8.81257e-04),
    9: (-5.71641, -1.27861e-01, 1.09937e-02, -8.98158e-03, 2.90494e-03, 2.19658e-04, -1.08892e-03, 3.16537e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8670189B2/embodiment-2")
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
