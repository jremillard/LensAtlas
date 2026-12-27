"""US8649113B1/table-24: miniature camera lens, 5 elements, 1.94 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.94 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.101, 0.22, (1.64, 23.3)),  # 1
    (0.791, 0.103, None),
    (INF, -0.053, None),  # 3: stop
    (0.79, 0.4, (1.544, 55.9)),
    (4.847, 0.041, None),  # 5
    (6.275, 0.22, (1.64, 23.3)),
    (1.955, 0.068, None),
    (10.824, 0.931, (1.544, 55.9)),
    (-0.522, 0.03, None),
    (1.896, 0.262, (1.535, 56.3)),  # 10
    (0.405, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.181, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.5775, 2.1409e-01, 1.0005e+00, -2.8209e+00, 4.5383e+00, -7.5683e-01, 0.0, 0.0),
    2: (-8.1818, 2.0444e-01, -1.8234e-01, 7.7621e+00, -4.8489e+01, 9.9756e+01, 0.0, 0.0),
    4: (-7.3717, 4.873e-02, 2.4655e-01, -4.9591e+00, 4.0093e+00, 0.0, 0.0, 0.0),
    5: (-30.0, -1.1703e+00, -1.2496e+00, -3.1658e+00, 1.7689e+01, 0.0, 0.0, 0.0),
    6: (-29.302, -1.8485e+00, 2.5335e+00, -2.4613e+01, 1.0172e+02, -1.1523e+02, 0.0, 0.0),
    7: (2.8286, -7.869e-01, 8.1869e-01, -8.704e-01, -2.0535e+00, 1.4156e-06, 0.0, 0.0),
    8: (-30.0, 1.5698e-01, -1.6331e+00, 7.1382e+00, -2.2028e+01, 3.6842e+01, -3.8397e+01, 1.6931e+01),
    9: (-4.0754, -3.9652e-01, 7.4336e-02, 1.3546e+00, -2.1201e+00, 8.2077e-01, 3.9664e+00, -3.817e+00),
    10: (-2.1149, -1.2961e+00, 1.5591e+00, -1.6505e+00, 1.5645e+00, -7.9119e-01, 2.0834e-01, -5.805e-02),
    11: (-4.05, -6.1402e-01, 9.0503e-01, -1.0502e+00, 7.6839e-01, -3.4467e-01, 8.7164e-02, -9.7253e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-24")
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
