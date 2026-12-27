"""US9274310B1/embodiment-1: miniature camera lens, 3 elements, 1.94 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.94 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.51, 0.31, (1.515, 57)),  # 1: stop
    (-8.91, 0.37, None),
    (-1.47, 0.85, (1.515, 57)),
    (-0.61, 0.13, None),
    (0.95, 0.26, (1.642, 22)),  # 5
    (0.45, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-20.0, 5.7719e-01, -2.7982e+00, 7.8476e+00, -1.5357e+01, -1.3359e-01, 6.696e-01),
    2: (-20.0, -2.2185e-01, -3.7423e-01, 5.3999e-01, -3.5228e+00, 2.6834e+00, 0.0),
    3: (-13.868, -6.0285e-01, -5.1521e-01, 4.2973e+00, -3.2765e+00, -7.9978e-01, 2.3561e-09),
    4: (-2.6352, -5.1716e-01, 1.2495e+00, -2.777e+00, 3.2382e+00, -1.3536e-03, -1.0881e+00),
    5: (-20.0, -4.0463e-01, 1.8777e-01, 2.4741e-01, -4.4163e-01, 2.9039e-01, -7.426e-02),
    6: (-4.4523, -3.7943e-01, 3.9587e-01, -2.8206e-01, 1.1301e-01, -1.9795e-02, 3.7188e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9274310B1/embodiment-1")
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
