"""US9341815B1/embodiment-4: miniature camera lens, 3 elements, 2.18 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.18 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.322, 0.497, (1.544, 55.9)),  # 1
    (-100.0, 0.049, None),
    (INF, 0.451, None),  # 3: stop
    (-1.123, 0.604, (1.544, 55.9)),
    (-0.458, 0.153, None),  # 5
    (-1.681, 0.314, (1.544, 55.9)),
    (0.902, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.116, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.52426, -7.1027e-02, 2.2864e-02, -3.9409e-01, 0.0, 0.0, 0.0, 0.0),
    2: (90.0, -2.0029e-01, 1.1469e-01, -1.1786e+00, 2.2456e+00, 0.0, 0.0, 0.0),
    4: (-0.40217, -2.4926e-01, -1.0944e+01, 1.0364e+02, -6.4592e+02, 2.7019e+03, -6.2081e+03, 5.7867e+03),
    5: (-2.4867, -2.7091e-01, -6.696e+00, 4.8873e+01, -1.8954e+02, 4.1185e+02, -4.4605e+02, 1.876e+02),
    6: (-90.0, -8.2354e-01, 1.9367e+00, -2.159e+00, 1.4054e+00, -5.4099e-01, 1.1404e-01, -1.0151e-02),
    7: (-8.153, -5.3275e-01, 8.0559e-01, -8.274e-01, 5.424e-01, -2.2105e-01, 5.0597e-02, -4.8952e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341815B1/embodiment-4")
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
