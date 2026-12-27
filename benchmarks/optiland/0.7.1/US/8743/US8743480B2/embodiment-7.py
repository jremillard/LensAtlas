"""US8743480B2/embodiment-7: wide-angle lens, 5 elements, 2.13 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.13 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.761, 0.642, (1.535, 56.3)),  # 1
    (-2.735, 0.525, None),
    (-2.569, 0.252, (1.535, 56.3)),
    (-3.855, -0.029, None),
    (INF, 0.175, None),  # 5: stop
    (3.654, 1.129, (1.542, 62.9)),
    (-1.012, 0.497, None),
    (-0.471, 0.362, (1.64, 23.3)),
    (-1.343, 0.095, None),
    (0.768, 0.736, (1.544, 55.9)),  # 10
    (1.739, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-16.329, 2.5177e-02, -2.9e-03, -5.9233e-05, 2.063e-04, -3.9178e-05, 2.7636e-06, 0.0),
    2: (-19.966, 4.4876e-02, -1.8e-02, 1.1067e-02, -4.7106e-03, 1.3516e-03, -1.6795e-04, 0.0),
    3: (3.0, -7.3885e-02, -1.854e-01, 1.4276e+00, -4.3439e+00, 8.5483e+00, -7.7488e+00, 0.0),
    4: (4.9978, -3.594e-01, 1.2342e-01, 2.1539e+00, -4.2357e+00, 2.2421e-01, -3.1319e-08, 0.0),
    6: (-2.281, -4.07e-01, 6.4067e-01, -2.1794e+00, 2.9501e+00, 3.9027e+00, -7.9339e+00, 0.0),
    7: (-5.7057, -5.9707e-01, 7.5347e-01, -9.3019e-01, 6.9246e-01, -3.6312e-01, 1.2553e-01, 0.0),
    8: (-3.0635, -6.105e-01, 1.7459e+00, -2.193e+00, 1.4619e+00, -4.5017e-01, 2.8297e-02, 0.0),
    9: (-0.68194, -1.4256e-01, 6.6792e-01, -6.1363e-01, 3.1062e-01, -8.8358e-02, 1.0791e-02, 1.4129e-05),
    10: (-5.9412, -8.5025e-03, -4.5501e-02, 3.0216e-02, -1.202e-02, 2.8239e-03, -3.2853e-04, 0.0),
    11: (-0.49205, -7.4592e-02, -2.5093e-02, 2.3219e-02, -9.1454e-03, 1.9288e-03, -2.1655e-04, 9.9178e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743480B2/embodiment-7")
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
