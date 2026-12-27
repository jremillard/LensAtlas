"""US12761451B2/embodiment-4: wide-angle lens, 6 elements, 1.52 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.52 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.364, 0.634, (1.511, 56.8)),  # 1
    (0.8941, 1.081, None),
    (INF, -0.065, None),
    (2.5034, 1.1, (1.669, 19.5)),
    (1.6552, 0.16, None),  # 5
    (INF, -0.039, None),  # 6: stop
    (1.7424, 1.041, (1.566, 37.4)),
    (-42.9294, 0.108, None),
    (INF, 0.021, None),
    (1.9382, 0.928, (1.544, 56)),  # 10
    (-2.0881, 0.2, None),
    (-0.6991, 0.342, (1.669, 19.5)),
    (-1.2231, 0.032, None),
    (1.0242, 0.633, (1.544, 56)),
    (1.9537, 0.6, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.17613, 1.0828331e-03, -2.5985011e-03, 5.8072343e-04, -3.724481e-05, 0.0, 0.0, 0.0),
    2: (-0.739, -2.980722e-02, 4.1776675e-02, -6.7800789e-02, 3.5198914e-02, -7.1480415e-03, 0.0, 0.0),
    4: (-4.43659, 3.8194725e-02, -4.7971325e-03, 1.9890047e-03, -7.2346582e-03, 3.8511879e-03, 0.0, 0.0),
    5: (-7.95924, 3.504539e-01, -1.5425342e-01, 9.8380728e-01, -4.5854001e+00, 1.105272e+01, 0.0, 0.0),
    7: (-9.45457, 2.3767013e-01, 1.444464e+00, -2.1495695e+01, 1.449995e+02, -4.7024582e+02, 5.917082e+02, 0.0),
    8: (-90.0, -5.411582e-01, 1.6503275e+00, -4.4138083e+00, 8.0172618e+00, -8.4497332e+00, 4.1166887e+00, 0.0),
    10: (-25.4798, -1.3934415e-01, 3.3780186e-01, -5.8397649e-01, 6.7286727e-01, -4.746131e-01, 1.4036045e-01, 0.0),
    11: (-0.732794, -3.5065871e-01, 6.7278508e-01, -5.5258319e-01, -6.0471858e-01, 1.5603859e+00, -1.1623445e+00, 2.9970011e-01),
    12: (-0.818725, 8.5352246e-01, -9.2636119e-01, 7.7032299e-01, -9.6343233e-01, 9.991465e-01, -5.3880023e-01, 1.1357969e-01),
    13: (-0.698678, 5.3024066e-01, -4.8249965e-01, 2.4060815e-01, -6.0725674e-02, 2.891187e-03, 4.5641923e-03, -1.2296154e-03),
    14: (-1.19096, -2.2533294e-01, 1.3887058e-01, -7.426286e-02, 2.3019106e-02, -3.9174279e-03, 3.5172709e-04, -1.3364579e-05),
    15: (-4.43065, 1.2096206e-02, -1.5717014e-02, -9.788764e-04, 2.0844606e-03, -5.6062397e-04, 6.3735179e-05, -2.6891835e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12761451B2/embodiment-4")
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
