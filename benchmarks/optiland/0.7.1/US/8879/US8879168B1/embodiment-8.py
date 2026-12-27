"""US8879168B1/embodiment-8: miniature camera lens, 4 elements, 1.61 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.61 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.028, None),  # 1: stop
    (1.186, 0.445, (1.514, 56.8)),
    (-1.1, 0.05, None),
    (-2.126, 0.18, (1.583, 30.2)),
    (1.92, 0.15, None),  # 5
    (-0.918, 0.372, (1.514, 56.8)),
    (-0.767, 0.052, None),
    (0.652, 0.391, (1.583, 30.2)),
    (0.539, 0.35, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.152, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.761, 6.5658e-01, -7.4461e+00, 4.9768e+01, -2.7285e+02, 0.0, 0.0, 0.0),
    3: (-22.083, -4.5729e+00, 1.9091e+01, -6.1712e+01, 3.4943e+01, 0.0, 0.0, 0.0),
    4: (-28.416, -4.6175e+00, 1.6271e+01, -6.9946e+01, 5.1243e+02, -2.7656e+03, 5.7177e+03, 0.0),
    5: (-49.879, -3.7268e-01, 3.6376e-01, -2.2339e+00, 3.4025e-01, 0.0, 0.0, 0.0),
    6: (-2.1111, 1.4015e+00, -1.0177e+01, 5.4947e+01, -2.2118e+02, 6.5704e+02, -1.0523e+03, 6.0774e+02),
    7: (-1.0312, -3.6295e+00, 3.0019e+01, -1.4551e+02, 3.9987e+02, -5.04e+02, 2.2633e+02, 0.0),
    8: (-11.875, -8.9434e-01, 1.1063e+00, -8.5947e-01, 1.7394e+00, -3.3564e+00, 2.5422e+00, -6.2829e-01),
    9: (-3.1264, -1.2229e+00, 2.7311e+00, -4.4207e+00, 4.6408e+00, -2.899e+00, 9.3393e-01, -1.1294e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879168B1/embodiment-8")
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
