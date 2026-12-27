"""US8345358B2/embodiment-5: camera lens, 6 elements, 3.36 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.36 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.5532, 0.8, (1.53, 55.8)),  # 1
    (1.51843, 3.007, None),
    (2.87522, 1.346, (1.53, 55.8)),
    (42.9185, 0.218, None),
    (INF, 1.466, None),  # 5: stop
    (4.252, 1.751, (1.755, 52.3)),
    (-3.509, 0.01, (1.514, 38.8)),
    (-3.509, 0.3, (1.847, 23.8)),
    (15.846, 0.744, None),
    (9.2601, 1.2, (1.53, 55.8)),  # 10
    (-26.8168, 1.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 1.363, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.759131, -3.64147e-03, -6.26993e-05, 1.82703e-06, -2.49451e-07),
    2: (-1.06188, 1.72315e-02, -5.42813e-04, 4.71397e-04, -8.03152e-05),
    3: (1.02585, -2.45784e-03, 9.49002e-04, -3.45011e-04, 6.80114e-05),
    4: (-1.0, 5.62837e-03, 6.4015e-03, -2.92462e-03, 1.16018e-03),
    10: (-9.89213, -2.63212e-02, 2.20131e-03, -2.15527e-03, 3.08103e-04),
    11: (-1.0, -8.95045e-03, -8.75349e-04, -1.08664e-04, 3.49265e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8345358B2/embodiment-5")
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
