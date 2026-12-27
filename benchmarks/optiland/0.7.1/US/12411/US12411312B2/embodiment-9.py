"""US12411312B2/embodiment-9: miniature camera lens, 2 elements, 0.43 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 0.43 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.017, None),  # 1: stop
    (-100.0, 0.274, (1.634, 20.4)),
    (-0.2512, -0.022, None),
    (INF, 0.096, None),
    (-0.2333, 0.221, (1.634, 20.4)),  # 5
    (-0.2434, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (90.0, 4.94709e+01, -1.10285e+04, 1.09481e+06, -6.22239e+07, 2.012e+09, -3.45243e+10, 2.44784e+11, 0.0),
    3: (-1.26277, 1.38498e+01, -1.17097e+03, 5.03162e+04, -1.21143e+06, 1.55011e+07, -7.80713e+07, 0.0, 0.0),
    5: (-2.1965, -6.65608e+00, 3.16069e+02, -9.18702e+03, 2.80506e+05, -3.7781e+06, 2.12519e+07, -3.76148e+07, 0.0),
    6: (-3.67531, -1.43492e+01, -3.40836e+02, 3.9572e+04, -1.44942e+06, 2.87179e+07, -3.22429e+08, 1.931e+09, -4.77191e+09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411312B2/embodiment-9")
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
