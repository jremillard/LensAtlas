"""US10795119B2/embodiment-4: wide-angle lens, 6 elements, 2.19 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.19 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.404, 0.3, (1.515, 56.8)),  # 1
    (2.282, 0.46, None),
    (INF, 0.022, None),  # 3: stop
    (7.528, 0.802, (1.55, 50.9)),
    (-1.064, 0.03, None),  # 5
    (3.698, 0.24, (1.666, 20.3)),
    (1.639, 0.202, None),
    (31.642, 0.474, (1.515, 56.8)),
    (2.21, 0.08, None),
    (2.248, 0.821, (1.544, 55.9)),  # 10
    (-1.859, 0.135, None),
    (1.816, 0.624, (1.61, 27)),
    (0.859, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.142, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (90.0, 2.8857e-01, -2.5156e-01, 2.5589e-01, -1.6707e-01, 5.9598e-02, -1.4365e-02, 0.0),
    2: (-11.048, 6.4135e-01, -4.4667e-01, 1.1619e+00, -1.0596e+00, 1.6549e+00, -1.2356e+00, 0.0),
    4: (0.0, -5.8262e-02, -2.8345e-01, 7.3691e-01, -2.6381e+00, 0.0, 0.0, 0.0),
    5: (0.051716, 7.5595e-02, -1.5815e-01, 2.0673e-01, -1.2762e+00, 2.783e+00, -2.42e+00, 0.0),
    6: (6.8361, -2.6024e-01, 3.2666e-01, -6.8092e-01, 7.0127e-01, -3.5681e-01, 6.1712e-02, 0.0),
    7: (-0.19435, -3.1534e-01, 4.4222e-01, -5.7649e-01, 4.6026e-01, -1.9944e-01, 0.0, 0.0),
    8: (-89.596, -1.6459e-02, -3.3139e-04, 1.6228e-01, -2.282e-01, 1.3345e-01, -3.01e-02, 0.0),
    9: (-25.439, -2.3271e-01, 5.0367e-01, -1.2534e+00, 1.7733e+00, -1.4411e+00, 6.1329e-01, -1.0364e-01),
    10: (-7.2794, -2.0697e-01, 3.6749e-01, -6.2432e-01, 6.0871e-01, -3.154e-01, 6.3228e-02, 0.0),
    11: (-0.062218, -3.2904e-01, 7.3571e-01, -9.6767e-01, 8.4053e-01, -4.3468e-01, 1.1858e-01, -1.2969e-02),
    12: (-32.141, -3.4369e-01, -1.1615e-01, 4.4359e-01, -4.0582e-01, 1.7932e-01, -3.7793e-02, 3.0227e-03),
    13: (-3.7701, -2.0896e-01, 1.3585e-01, -5.6926e-02, 1.4656e-02, -2.2576e-03, 1.8848e-04, -6.4662e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795119B2/embodiment-4")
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
