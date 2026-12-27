"""US12405447B2/embodiment-7: wide-angle lens, 8 elements, 2.33 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.33 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.515, 0.8, (1.734, 51.5)),  # 1
    (3.3608, 3.759, None),
    (-4.3171, 1.466, (1.544, 56)),
    (-12.6758, 1.861, None),
    (INF, 0.056, None),  # 5: stop
    (13.3969, 1.021, (1.589, 61.1)),
    (-7.3443, 0.615, None),
    (14.3929, 1.076, (1.534, 56)),
    (-7.5051, 0.119, None),
    (INF, -0.019, None),  # 10
    (5.3638, 1.762, (1.734, 51.5)),
    (-5.7679, 0.005, (1.55, 43.9)),
    (-5.7679, 0.6, (1.922, 20.9)),
    (27.6149, 0.487, None),
    (-28.9213, 0.36, (1.686, 18.4)),  # 15
    (14.9801, 1.5, None),
    (INF, 0.7, (1.516, 64.1)),
    (INF, 0.827, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.111332, 1.3541242e-02, -6.0590696e-04, -7.2486615e-05, 2.4948929e-05, -3.2565941e-06, 1.9449177e-07, -3.7074481e-09, 0.0, 0.0),
    4: (33.0833, 2.0516852e-02, 2.1415822e-04, 4.0121107e-04, -4.1541338e-04, 2.2184576e-04, -5.1448809e-05, 4.6529513e-06, 0.0, 0.0),
    8: (-53.7767, 7.1703393e-03, 9.8658087e-04, -1.1835713e-03, 8.9950164e-04, -4.1071311e-04, 1.0958956e-04, -1.5817503e-05, 9.4940735e-07, 0.0),
    9: (9.02818, 4.3252912e-03, 9.5882626e-04, -3.606242e-04, 3.153365e-04, -1.5538857e-04, 4.4700011e-05, -6.8289556e-06, 4.3323005e-07, 0.0),
    15: (90.0, -1.9221546e-02, 7.6570636e-03, -7.0815953e-03, 4.623931e-03, -1.9883666e-03, 5.2678944e-04, -8.2501482e-05, 6.8085197e-06, -2.1994732e-07),
    16: (0.703796, -8.6415383e-03, 6.7284781e-03, -5.2350346e-03, 3.2743737e-03, -1.3748873e-03, 3.6496647e-04, -5.9218245e-05, 5.3704376e-06, -2.0871695e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12405447B2/embodiment-7")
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
