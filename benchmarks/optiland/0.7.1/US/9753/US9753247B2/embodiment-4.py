"""US9753247B2/embodiment-4: miniature camera lens, 4 elements, 4.42 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.42 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.018, 0.3, (1.544, 55.9)),  # 1
    (15.556, -0.028, None),
    (INF, 0.864, None),  # 3: stop
    (-0.744, 0.35, (1.65, 21.4)),
    (-1.01, 0.07, None),  # 5
    (1.554, 0.84, (1.544, 55.9)),
    (465.116, 0.091, None),
    (-3.359, 0.826, (1.64, 23.3)),
    (88.106, 1.5, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.968, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.7746, -5.4743e-02, -8.654e-02, 8.2441e-03, -6.4943e-02, 0.0, 0.0),
    2: (-10.0, -1.2101e-01, -6.991e-02, -3.2671e-02, 1.2589e-02, 0.0, 0.0),
    4: (-2.3461, -1.1896e-01, -2.7548e-02, 3.3012e-01, -1.7093e-01, 1.2268e-02, -2.9553e-03),
    5: (-2.4089, -9.5718e-02, 3.0334e-02, 1.264e-01, -5.5507e-02, 2.0941e-03, -2.0998e-05),
    6: (-6.1682, 1.0247e-02, -9.3197e-03, 3.3709e-03, -3.1794e-04, 0.0, 0.0),
    7: (-1.0, -1.677e-02, 1.6205e-02, -5.745e-03, 9.4727e-04, 0.0, 0.0),
    8: (-9.9064, 8.7957e-02, -1.4411e-02, -7.4225e-04, 3.8013e-04, 0.0, 0.0),
    9: (-1.0, 7.1112e-02, -8.5486e-03, -1.4382e-03, 3.2663e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753247B2/embodiment-4")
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
