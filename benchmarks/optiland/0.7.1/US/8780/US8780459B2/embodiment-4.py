"""US8780459B2/embodiment-4: miniature camera lens, 5 elements, 2.95 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.95 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.72, 0.395, (1.544, 55.9)),  # 1
    (-9.384, -0.005, None),
    (INF, 0.123, None),  # 3: stop
    (-2.275, 0.283, (1.64, 23.3)),
    (-2.022, 0.341, None),  # 5
    (-1.499, 0.26, (1.64, 23.3)),
    (37.968, 0.078, None),
    (-13.837, 1.012, (1.544, 55.9)),
    (-0.644, 0.181, None),
    (-30.307, 0.405, (1.53, 55.8)),  # 10
    (0.803, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.285, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-11.835, 1.8411e-01, -2.3323e-01, -6.0666e-01, 5.2851e-01, -2.9374e-01, 1.855e-01),
    2: (-35.721, -1.1054e-01, -3.8636e-01, 6.6428e-01, -3.4499e-01, -1.0304e+00, 1.4215e+00),
    4: (-10.803, 3.9606e-02, -2.9265e-01, 1.6517e+00, -1.7164e+00, 1.242e+00, -7.4013e-01),
    5: (-3.2337, 7.0923e-02, 8.1319e-03, -1.8491e-01, 8.8612e-01, 3.6308e-01, -4.692e-01),
    6: (-2.3902, -3.6849e-01, -5.6447e-01, 4.9326e-01, 6.4244e-01, 3.3098e-01, 0.0),
    7: (1.0, -1.5114e-01, -1.1678e-01, 1.6374e-01, -2.4468e-02, 1.1698e-02, 0.0),
    8: (-50.0, -2.2401e-02, 8.1115e-02, -2.4457e-01, 2.9785e-01, -1.6012e-01, 3.3058e-02),
    9: (-3.0017, -2.6624e-01, 2.231e-01, -1.3868e-01, 7.3858e-02, -1.4052e-02, -3.8509e-04),
    10: (-1.1021, -2.4816e-02, -2.7843e-02, 1.193e-02, -8.2825e-04, -1.5504e-04, 1.7515e-05),
    11: (-6.6324, -5.7947e-02, 1.4158e-02, -5.463e-03, 1.551e-03, -2.3963e-04, 1.4898e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780459B2/embodiment-4")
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
