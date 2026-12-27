"""US9791670B2/embodiment-3: wide-angle lens, 6 elements, 1.22 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.22 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.0, 0.24, (1.544, 55.9)),  # 1
    (0.623, 0.558, None),
    (1.234, 0.401, (1.639, 23.5)),
    (1.55, 0.214, None),
    (INF, -0.052, None),  # 5: stop
    (1.457, 0.359, (1.544, 55.9)),
    (-5.78, 0.037, None),
    (4.765, 0.532, (1.544, 55.9)),
    (-0.624, 0.052, None),
    (-1.116, 0.26, (1.639, 23.5)),  # 10
    (1.678, 0.122, None),
    (0.694, 0.493, (1.544, 55.9)),
    (1.161, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.266, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.6651, 4.9732e-02, -1.4418e-01, 1.2291e-01, -4.9994e-02, 6.9888e-03, 0.0),
    2: (-0.74191, 3.1281e-02, -3.0106e-01, -5.5456e-01, 6.6756e-01, -1.4797e-01, 0.0),
    3: (0.15808, -2.9219e-01, -6.9012e-02, -8.801e-01, 3.8858e+00, -3.4025e+00, 0.0),
    4: (-49.821, 2.1238e+00, -1.4986e+01, 1.3307e+02, -5.9453e+02, 1.2908e+03, 0.0),
    6: (-41.944, 1.7435e+00, -7.8759e+00, 2.9283e+01, -3.1698e+01, -1.5926e+02, 0.0),
    7: (77.108, -1.5372e+00, 4.1014e-02, -1.7734e+01, 1.0875e+02, -2.4371e+02, 0.0),
    8: (-20.23, -1.402e+00, 1.3879e-01, -1.9381e+01, 4.2267e+01, 0.0, 0.0),
    9: (-1.0363, 3.3735e+00, -3.2539e+01, 1.4231e+02, -3.3557e+02, 3.4845e+02, 0.0),
    10: (0.27882, 3.3679e+00, -3.0602e+01, 1.157e+02, -2.5375e+02, 2.6826e+02, -6.0171e+01),
    11: (-89.105, 2.4872e-01, -2.2698e+00, 5.6244e+00, -7.8399e+00, 5.8524e+00, -1.7946e+00),
    12: (-7.6251, -2.2356e-01, 1.879e-01, 3.0428e-02, -2.2646e-01, 1.5386e-01, -3.1275e-02),
    13: (-0.4922, -5.8941e-01, 4.7706e-01, -3.3868e-01, 1.5986e-01, -5.13e-02, 7.5929e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791670B2/embodiment-3")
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
