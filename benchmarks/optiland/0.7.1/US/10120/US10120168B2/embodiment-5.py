"""US10120168B2/embodiment-5: camera lens, 4 elements, 10.911 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.911 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.343, None),  # 1: stop
    (4.694993186, 1.194, (1.544, 55.96)),
    (10.35463548, 0.025, None),
    (6.285292027, 0.4, (1.66, 20.4)),
    (3.675922393, 0.058, None),  # 5
    (4.420467862, 2.247, (1.544, 55.96)),
    (-86.65974014, 4.107, None),
    (-8.159088928, 1.343, (1.66, 20.4)),
    (9.199210844, 0.116, None),
    (INF, 0.5, (1.517, 64.13)),  # 10
    (INF, 1.005, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.33869, 1.166582e-02, -2.418735e-03, 3.055429e-04, -3.441749e-05, 1.65497e-06, -3.731149e-09, -1.356047e-09),
    3: (0.0, 1.503183e-02, -5.999387e-03, 7.107695e-04, -4.13542e-05, 7.020296e-07, 3.58072e-08, -1.407835e-09),
    4: (0.0, 7.082855e-03, -3.540396e-03, 6.539935e-04, -7.404378e-05, 5.252761e-06, -2.001017e-07, 3.039063e-09),
    5: (0.0, -1.301872e-02, 2.395922e-03, -3.461682e-04, 3.123056e-05, -3.03369e-06, 2.440528e-07, -8.466106e-09),
    6: (0.0, -4.908348e-03, 1.359669e-03, -3.723532e-04, 6.254493e-05, -5.341744e-06, 2.354392e-07, -4.234854e-09),
    7: (0.0, 1.902303e-03, 6.157765e-04, -2.616993e-04, 7.076076e-05, -1.052788e-05, 8.950113e-07, -3.087408e-08),
    8: (0.0, -2.51552e-02, 2.029833e-03, 4.54044e-05, -4.086961e-04, 1.473443e-04, -2.43186e-05, 1.496527e-06),
    9: (-39.37373, -1.937128e-02, 2.740034e-03, -4.045729e-04, 2.404788e-05, 8.489116e-07, -1.907947e-07, 7.252326e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10120168B2/embodiment-5")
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
