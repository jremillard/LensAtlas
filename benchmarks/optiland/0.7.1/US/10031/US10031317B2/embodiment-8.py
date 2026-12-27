"""US10031317B2/embodiment-8: miniature camera lens, 3 elements, 3.99 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.99 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.37, None),  # 1: stop
    (1.046, 0.549, (1.544, 55.9)),
    (-11.416, 0.083, None),
    (-9.989, 0.623, (1.639, 23.5)),
    (1.64, 1.159, None),  # 5
    (-2.348, 0.505, (1.639, 23.5)),
    (-3.593, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.98183, 3.9497e-02, 3.3371e-01, -1.0291e+00, 1.6446e+00, -8.851e-01, 0.0),
    3: (41.673, 9.6055e-02, 5.1733e-02, -1.4696e-01, 7.7619e-01, -9.5869e-01, 0.0),
    4: (31.824, 1.6607e-01, 1.2189e-01, -3.876e-01, 9.253e-01, -1.1126e+00, 0.0),
    5: (-89.88, 2.6107e+00, -2.1137e+01, 1.473e+02, -5.9323e+02, 1.2666e+03, -1.0836e+03),
    6: (0.63861, 5.7408e-02, -1.3229e+00, 4.1269e+00, -7.1585e+00, 6.9024e+00, -2.6428e+00),
    7: (-5.7821, 4.4694e-03, -7.1468e-01, 1.4575e+00, -1.6358e+00, 9.5921e-01, -2.1527e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031317B2/embodiment-8")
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
