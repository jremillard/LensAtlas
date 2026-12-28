"""US10306031B2/embodiment-12: miniature camera lens, 6 elements, 7.56 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.56 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.635, None),  # 1: stop
    (1.928, 0.906, (1.545, 56.1)),
    (213.628, 0.168, None),
    (-12.063, 0.246, (1.661, 20.3)),
    (16.614, 0.416, None),  # 5
    (INF, 0.364, None),
    (39.664, 0.275, (1.584, 28.2)),
    (5.22, 0.616, None),
    (224.141, 0.3, (1.661, 20.3)),
    (-346.868, 1.389, None),  # 10
    (-5.899, 0.36, (1.544, 56)),
    (8.27, 0.077, None),
    (52.864, 0.89, (1.661, 20.3)),
    (-12.308, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.369, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.046019, -6.985e-04, 2.1416e-03, -2.1973e-03, 8.4095e-04, 1.3087e-04, 0.0, 0.0),
    3: (-90.0, 2.0423e-02, -2.0233e-02, 2.2709e-02, -6.9097e-03, -4.1535e-05, 0.0, 0.0),
    4: (70.204, 7.7446e-02, -5.2001e-02, 7.0308e-02, -3.6449e-02, 4.7826e-03, 0.0, 0.0),
    5: (-13.335, 7.5445e-02, -3.9695e-02, 7.4275e-02, -4.2329e-02, 4.5589e-03, 0.0, 0.0),
    7: (-77.852, 2.5105e-03, 5.633e-02, -1.4551e-02, 1.2481e-02, -8.903e-03, 0.0, 0.0),
    8: (-43.528, 1.0645e-02, 5.3601e-02, -3.8008e-02, 5.0859e-02, -1.9838e-02, 0.0, 0.0),
    9: (31.315, -1.3987e-01, -7.9017e-02, 1.7673e-01, -2.6363e-01, 1.8483e-01, -4.438e-02, 0.0),
    10: (64.202, -1.0199e-01, -3.3342e-02, 6.9641e-02, -7.421e-02, 4.2139e-02, -8.4376e-03, 0.0),
    11: (-28.694, -6.2443e-02, 3.1143e-02, -1.779e-02, 5.2839e-03, -6.9913e-04, 3.4949e-05, -1.2067e-07),
    12: (-15.957, -3.2825e-02, 1.1499e-02, -6.8336e-03, 2.1296e-03, -3.6172e-04, 3.1344e-05, -1.0561e-06),
    13: (-77.183, -6.5552e-03, -9.0349e-03, 4.6478e-03, -9.5018e-04, 1.0466e-04, -6.1296e-06, 1.4846e-07),
    14: (0.010186, -1.738e-02, -2.422e-03, 1.5165e-03, -1.8594e-04, 9.5197e-06, -1.9837e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10306031B2/embodiment-12")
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
