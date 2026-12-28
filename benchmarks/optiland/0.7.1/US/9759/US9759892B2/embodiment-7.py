"""US9759892B2/embodiment-7: wide-angle lens, 5 elements, 2.94 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.94 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-114.479, 0.642, (1.544, 56)),  # 1
    (2.521, 2.22, None),
    (-20.391, 3.2, (1.607, 26.6)),
    (-18.397, 0.546, None),
    (-60.848, 0.868, (1.544, 56)),  # 5
    (-4.268, -0.192, None),
    (INF, 1.904, None),  # 7: stop
    (4.177, 3.094, (1.544, 56)),
    (-2.461, 0.127, None),
    (-1.875, 0.5, (1.65, 21.4)),  # 10
    (-5.809, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.269, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 2.4287e-03, -1.8396e-04, 6.3597e-06, -7.6481e-08, -1.8707e-11),
    2: (-0.70955, 9.6538e-03, -6.5465e-04, 4.8495e-04, -4.3345e-05, 4.443e-18),
    3: (17.753, -1.1056e-03, 4.4586e-04, -1.8231e-04, -1.1791e-06, 0.0),
    4: (33.834, 1.9291e-02, 7.0915e-04, -3.2362e-04, 1.4124e-04, 0.0),
    5: (99.0, 1.4446e-02, 1.4392e-03, -1.4226e-03, 4.1314e-04, 0.0),
    6: (0.77081, -4.9645e-03, 2.7118e-03, -1.4375e-03, 3.6249e-04, 0.0),
    8: (1.344, -7.3244e-03, -3.399e-04, 4.6931e-05, -2.1612e-05, 0.0),
    9: (-0.45266, 3.4734e-03, 1.3877e-03, -2.7835e-04, 2.7612e-05, 0.0),
    10: (-0.60359, 3.0261e-02, -3.6168e-03, 2.9862e-04, 1.5974e-05, 0.0),
    11: (-0.087986, 2.2336e-02, -3.8355e-03, 3.6214e-04, -1.3171e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9759892B2/embodiment-7")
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
