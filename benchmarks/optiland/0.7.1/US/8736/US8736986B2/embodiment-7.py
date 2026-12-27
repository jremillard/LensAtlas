"""US8736986B2/embodiment-7: miniature camera lens, 2 elements, 2.47 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.47 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.052, None),  # 1: stop
    (1.501, 1.13, (1.544, 55.9)),
    (-3.951, 0.21, None),
    (INF, 0.22, None),
    (5.549, 0.808, (1.583, 30.2)),  # 5
    (1.363, 0.2, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.258, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.978, -2.3625e-01, 3.4574e+00, -2.0863e+01, 5.3216e+01, -4.4781e+01, 0.0),
    3: (29.913, -3.3462e-01, 7.5634e-01, -2.5463e+00, 3.4406e+00, -1.5102e+00, 0.0),
    5: (-30.0, -7.4073e-01, -6.9703e-01, 8.2879e+00, -4.3892e+01, 9.7113e+01, -8.8882e+01),
    6: (-6.1946, -2.1365e-01, 2.0237e-01, -2.0466e-01, 1.3535e-01, -5.2391e-02, 8.7521e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736986B2/embodiment-7")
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
