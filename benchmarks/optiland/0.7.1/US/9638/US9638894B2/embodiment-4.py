"""US9638894B2/embodiment-4: miniature camera lens, 5 elements, 4.38 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.38 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.45, None),  # 1: stop
    (1.805, 0.757, (1.544, 55.9)),
    (12.247, 0.035, None),
    (6.089, 0.25, (1.639, 23.5)),
    (2.409, 0.324, None),  # 5
    (9.971, 0.654, (1.544, 55.9)),
    (-13.217, 0.712, None),
    (7.036, 0.589, (1.639, 23.5)),
    (7.357, 0.212, None),
    (1.992, 0.657, (1.535, 55.7)),  # 10
    (1.364, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.22423, 9.846e-03, -4.0405e-02, 8.8242e-02, -1.0713e-01, 6.7307e-02, -1.737e-02, 0.0),
    3: (-89.825, -1.0013e-01, 3.8204e-01, -8.3229e-01, 9.2467e-01, -4.9423e-01, 1.0003e-01, 0.0),
    4: (-63.991, -1.5689e-01, 4.6806e-01, -9.3962e-01, 1.0238e+00, -5.4706e-01, 1.141e-01, 0.0),
    5: (-23.276, 7.9003e-02, -4.0529e-02, -3.6205e-02, 1.3757e-01, -1.2992e-01, 4.7283e-02, 0.0),
    6: (-90.0, -6.0201e-02, 4.3068e-02, -1.3705e-01, 2.1515e-01, -1.8237e-01, 5.8617e-02, 0.0),
    7: (-43.26, -2.3126e-02, -1.4572e-01, 3.0353e-01, -3.7541e-01, 2.7257e-01, -1.0784e-01, 1.8249e-02),
    8: (-68.947, 8.4239e-02, -1.087e-01, 3.4158e-02, 3.8462e-03, -6.6828e-03, 1.1956e-03, 0.0),
    9: (-30.724, 8.6829e-02, -1.1537e-01, 5.9411e-02, -1.7997e-02, 2.8487e-03, -1.7735e-04, 0.0),
    10: (-3.4774, -1.4455e-01, 7.1454e-03, 1.1681e-02, -3.3188e-03, 4.0245e-04, -2.3553e-05, 5.4021e-07),
    11: (-1.3889, -2.0297e-01, 8.3516e-02, -2.684e-02, 5.8825e-03, -7.7956e-04, 5.5493e-05, -1.6147e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9638894B2/embodiment-4")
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
