"""US9667847B2/embodiment-1: miniature camera lens, 4 elements, 3.84 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.84 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.302, None),  # 1: stop
    (1.163, 0.644, (1.514, 56.8)),
    (-5.934, 0.05, None),
    (4.359, 0.331, (1.65, 21.5)),
    (1.31, 1.102, None),  # 5
    (-6.264, 0.521, (1.65, 21.5)),
    (-2.224, 0.123, None),
    (-0.96, 0.382, (1.514, 56.8)),
    (-2.466, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.119, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.3528, 1.6123e-01, 2.1175e-04, -1.8619e-01, 3.4044e-01, -2.3688e-01, -1.0394e-01),
    3: (18.897, -3.9801e-03, 1.8424e-01, -6.551e-01, 1.0589e+00, -1.1615e+00, 5.1454e-01),
    4: (-50.0, -4.6769e-02, 2.5042e-01, -4.6205e-01, 4.1566e-01, -6.4786e-02, 1.4934e-02),
    5: (-0.44938, -5.0144e-02, 1.0705e-01, 1.8165e+00, -8.4125e+00, 1.899e+01, -1.5029e+01),
    6: (16.167, -2.8189e-01, -2.7193e-02, -4.0635e-01, -1.0824e-01, -3.8909e-01, 7.9982e-01),
    7: (0.92113, -1.1466e-01, 6.2295e-01, -2.8704e+00, 5.4758e+00, -5.3546e+00, 2.1319e+00),
    8: (-0.17795, 6.1855e-01, -5.1667e-01, -8.5501e-01, 3.648e+00, -4.3942e+00, 1.8837e+00),
    9: (-48.785, 8.3284e-02, -3.8602e-01, 4.2455e-01, -2.1659e-01, 1.8336e-02, 9.4135e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9667847B2/embodiment-1")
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
