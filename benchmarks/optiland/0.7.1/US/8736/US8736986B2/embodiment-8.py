"""US8736986B2/embodiment-8: miniature camera lens, 2 elements, 2.7 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.7 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.805, 0.563, (1.53, 55.8)),  # 1
    (-58.864, 0.1, None),
    (INF, 0.761, None),  # 3: stop
    (2.812, 0.905, (1.583, 30.2)),
    (3.586, 0.3, None),  # 5
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.609, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.1011, -1.7076e-02, -1.465e-01, -2.4094e-01, 7.3965e-01, -1.3943e+00, 7.0426e-01, 0.0),
    2: (-100.0, -1.7508e-01, -2.2063e-01, -2.084e-01, 1.7471e+00, -1.3939e+00, -9.6263e-06, 0.0),
    4: (3.8977, -2.0375e-01, 1.3417e-01, -1.3686e+00, 3.1317e+00, -3.0519e+00, 2.0465e-01, 0.0),
    5: (1.4084, 7.0549e-03, -1.5977e-01, 1.0028e-01, -4.8945e-02, 1.6473e-02, -7.8777e-03, 1.6093e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736986B2/embodiment-8")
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
