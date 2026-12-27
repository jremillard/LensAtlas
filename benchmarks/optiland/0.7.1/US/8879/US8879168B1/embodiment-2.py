"""US8879168B1/embodiment-2: miniature camera lens, 4 elements, 1.51 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.51 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.028, None),  # 1: stop
    (-86.606, 0.436, (1.544, 55.9)),
    (-0.633, 0.071, None),
    (-4.836, 0.2, (1.634, 23.8)),
    (1.681, 0.159, None),  # 5
    (-1.02, 0.6, (1.53, 55.8)),
    (-0.463, 0.05, None),
    (0.777, 0.23, (1.614, 25.6)),
    (0.393, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.221, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-50.0, -4.3604e-01, -5.9937e+00, 3.4911e+01, -1.5257e+02, 0.0, 0.0, 0.0),
    3: (-6.9298, -2.1551e+00, 4.707e+00, -1.2381e+01, 6.2575e+00, 0.0, 0.0, 0.0),
    4: (-50.0, -1.6947e-01, -7.6697e+00, 3.393e+01, -7.95e+01, 8.7499e+01, 0.0, 0.0),
    5: (1.1548, -7.1585e-01, -7.3869e-01, 2.2634e+00, -1.7362e+00, 0.0, 0.0, 0.0),
    6: (-4.0113, 2.1754e-01, -1.05e+00, 6.5452e+00, -1.1172e+01, 7.8088e+00, -1.8631e+00, 0.0),
    7: (-1.5741, 1.9784e-01, -6.8326e-01, -3.9918e+00, 1.7017e+01, -1.8247e+01, 6.0668e+00, -1.6943e-01),
    8: (-16.288, 2.1845e-01, -2.8538e+00, 6.7936e+00, -7.6381e+00, 3.2857e+00, 3.035e-03, -2.0974e-01),
    9: (-4.5667, -2.6492e-01, -6.7027e-01, 2.5267e+00, -3.6515e+00, 2.6224e+00, -8.9191e-01, 1.099e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879168B1/embodiment-2")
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
