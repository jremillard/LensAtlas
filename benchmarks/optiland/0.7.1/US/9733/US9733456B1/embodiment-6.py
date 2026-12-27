"""US9733456B1/embodiment-6: miniature camera lens, 6 elements, 6.814 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.814 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (5.708569159, 0.875, (1.545, 55.96)),
    (17.88409061, 0.0, None),
    (INF, 0.717, None),
    (10.6176889, 0.3, (1.642, 22.46)),  # 5
    (5.99237473, 0.281, None),
    (201.6615866, 0.811, (1.545, 55.96)),
    (13.66428958, 0.152, None),
    (3.581705811, 0.752, (1.545, 55.96)),
    (35.8420161, 1.383, None),  # 10
    (-4.006448578, 1.517, (1.545, 55.96)),
    (-1.96726607, 0.1, None),
    (4.571123812, 1.318, (1.642, 22.46)),
    (1.787842752, 1.369, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-5.940319, 2.72492e-03, -8.701903e-04, 7.638899e-05, 1.065606e-04, -9.866626e-05, 2.805404e-05, -2.987665e-06, 1.181645e-09),
    3: (0.0, -6.72916e-03, 1.044848e-03, -1.574474e-03, 8.275946e-04, -2.711028e-04, 4.597138e-05, -3.322737e-06, 0.0),
    5: (0.0, -2.639899e-02, -6.874585e-04, -4.116065e-04, 7.152446e-04, -2.660739e-04, 4.211217e-05, -2.660233e-06, 0.0),
    6: (-34.20351, 1.245146e-03, -8.058464e-03, 2.994098e-03, -5.972289e-04, 6.443795e-05, -3.490496e-06, 5.731588e-08, 0.0),
    7: (0.0, 4.531196e-03, 2.766372e-04, -4.25262e-04, 3.544996e-05, 8.145265e-06, -2.705184e-06, 1.99488e-07, 0.0),
    8: (0.0, -3.00094e-02, 5.69489e-03, -9.109027e-04, 9.704185e-05, -5.773263e-06, -4.648318e-07, 6.222775e-08, 0.0),
    9: (-0.4703127, -1.984176e-02, 4.625833e-03, -1.37219e-03, 2.402143e-04, -2.474982e-05, 1.318423e-06, -2.693431e-08, 0.0),
    10: (0.0, 8.892348e-03, -3.414063e-04, -6.87102e-04, 1.642414e-04, -1.807067e-05, 9.760321e-07, -2.024788e-08, 0.0),
    11: (0.1928483, -2.405711e-03, 7.221616e-04, -4.944835e-05, -5.032614e-05, 1.280032e-05, -1.016274e-06, 2.716733e-08, 0.0),
    12: (-1.269521, 1.120615e-02, -3.225549e-03, 6.058979e-04, -9.681623e-05, 9.945367e-06, -4.967274e-07, 9.190752e-09, 0.0),
    13: (-19.91663, 2.870455e-03, -1.378308e-03, 1.634284e-04, -1.097773e-05, 4.019509e-07, -7.064385e-09, 4.190802e-11, 0.0),
    14: (-4.122518, -3.127565e-03, 7.908009e-05, 1.625129e-06, -2.39164e-07, 7.847476e-09, -1.128911e-10, 6.248414e-13, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733456B1/embodiment-6")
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
