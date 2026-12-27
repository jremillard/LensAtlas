"""US10185125B2/embodiment-1: miniature camera lens, 5 elements, 2.89 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.89 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.149, 0.395, (1.544, 55.9)),  # 1
    (2.796, 0.063, None),
    (INF, 0.147, None),  # 3: stop
    (100.0, 0.352, (1.544, 55.9)),
    (-2.3, 0.086, None),  # 5
    (-2.573, 0.23, (1.671, 19.5)),
    (59.992, 0.261, None),
    (-5.828, 0.894, (1.614, 26)),
    (-0.678, 0.03, None),
    (13.263, 0.311, (1.614, 26)),  # 10
    (0.597, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.179, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.59764, -7.8237e-02, 2.7393e-01, -1.7651e+00, 4.0926e+00, -4.7871e+00, 7.4303e-01, 0.0),
    2: (-2.8496, -1.6112e-02, -2.1375e-01, 4.1203e-01, -2.3094e+00, 1.8909e+00, 0.0, 0.0),
    4: (16.261, -2.3763e-01, 4.9292e-01, -7.464e+00, 3.6093e+01, -8.8696e+01, 8.4238e+01, 0.0),
    5: (1.3038, -6.9002e-01, 1.5076e+00, -1.5598e+00, -1.8592e+00, 2.4695e+00, 0.0, 0.0),
    6: (12.09, -1.0531e+00, 3.4547e+00, -4.1067e+00, -2.1311e+00, 7.0217e+00, -3.7791e+00, 0.0),
    7: (-36.637, -7.3084e-01, 2.0152e+00, -3.5976e+00, 4.2254e+00, -4.2013e+00, 2.3075e+00, 0.0),
    8: (-59.003, -3.0066e-01, 4.0055e-02, -1.3519e+00, 3.2777e+00, -2.2355e+00, -1.5163e+00, 1.8559e+00),
    9: (-5.5102, -2.5263e-01, -3.551e-01, 1.2277e+00, -1.9959e+00, 1.8499e+00, -8.4376e-01, 1.466e-01),
    10: (38.591, -4.6549e-01, -2.1437e-01, 9.1709e-01, -8.0362e-01, 3.3953e-01, -7.2035e-02, 6.0997e-03),
    11: (-5.8795, -2.9468e-01, 2.4713e-01, -1.4143e-01, 5.3563e-02, -1.2868e-02, 1.7549e-03, -1.0328e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185125B2/embodiment-1")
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
