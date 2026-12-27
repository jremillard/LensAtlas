"""US11640044B2/embodiment-9: miniature camera lens, 4 elements, 2.41 mm, f/1.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.41 / 1.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.228, None),  # 1: stop
    (1.436, 0.505, (1.704, 29.2)),
    (2.759, 0.318, None),
    (203.542, 0.38, (1.637, 20.4)),
    (-6.262, 0.248, None),  # 5
    (-1.025, 0.525, (1.619, 23.3)),
    (-0.795, 0.01, None),
    (1.384, 0.428, (1.629, 21.8)),
    (0.817, 0.5, None),
    (INF, 0.08, (1.51, 64.2)),  # 10
    (INF, 0.493, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3343, 3.5787e-02, 1.7787e-01, -6.5441e-01, 1.0055e+00, -5.4588e-01, -1.7034e-01, 0.0),
    3: (6.3565, -4.9881e-02, -4.0814e-01, 1.5443e+00, -5.2769e+00, 8.1632e+00, -6.6066e+00, 2.2806e+00),
    4: (-89.972, -3.0267e-01, 6.2513e-01, -6.3569e+00, 2.5668e+01, -6.5289e+01, 8.7135e+01, -4.4184e+01),
    5: (-48.494, -9.6327e-02, -9.2262e-01, 3.3913e+00, -8.7653e+00, 1.2365e+01, -7.0062e+00, 1.0664e+00),
    6: (0.11219, 5.4399e-01, -2.578e+00, 8.7026e+00, -1.8769e+01, 2.877e+01, -2.4759e+01, 8.7402e+00),
    7: (-6.1301, -9.7256e-01, 2.7659e+00, -6.375e+00, 9.7826e+00, -8.3215e+00, 3.5985e+00, -6.2474e-01),
    8: (-0.7029, -5.8326e-01, 5.7715e-01, -4.0796e-01, 1.8578e-01, -5.1432e-02, 7.8871e-03, -5.1549e-04),
    9: (-5.2049, -2.3673e-01, 2.0545e-01, -1.2917e-01, 5.1537e-02, -1.2748e-02, 1.7819e-03, -1.064e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11640044B2/embodiment-9")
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
