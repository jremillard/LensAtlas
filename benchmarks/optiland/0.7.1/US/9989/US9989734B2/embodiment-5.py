"""US9989734B2/embodiment-5: miniature camera lens, 4 elements, 2.71 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.71 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (1.570226694, 0.446, (1.544, 56.09)),
    (-29.26501023, 0.176, None),
    (-13.36490248, 0.459, (1.636, 23.89)),
    (4.089913002, 0.297, None),  # 5
    (-1.915872103, 0.5, (1.544, 56.09)),
    (-0.666893923, 0.025, None),
    (1.88904663, 0.436, (1.544, 56.09)),
    (0.626681624, 0.287, None),
    (INF, 0.2, (1.517, 64.13)),  # 10
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.1370873, -7.017318e-02, -1.419323e-01, -4.460536e-01, 1.065359e+00, -2.981852e+00, 3.392999e-01, -2.297285e+02, 1.385918e+02, -3.506966e+01),
    3: (-0.281144, -3.317722e-01, -1.07515e-01, -1.129993e+00, 3.561075e+00, -5.017304e+00, 2.326448e+00, 8.045808e+00, -1.221506e+00, 1.406385e-01),
    4: (-0.6717562, -3.275127e-01, -5.832151e-01, 1.696151e+00, -2.553664e+00, 5.41885e+00, -4.045887e+00, -6.30979e+02, 4.48459e+02, -1.380228e+02),
    5: (4.853977, -4.854974e-02, -1.853777e-01, 2.849769e-01, 2.089337e-01, -7.101936e-01, 4.956591e-01, -7.956394e+01, 2.631311e+01, -3.193777e+00),
    6: (-4.387058, 2.576799e-01, -7.027565e-01, 1.407444e+00, -1.662989e+00, 1.828188e+00, -1.778006e+00, 6.52528e-01, 3.704785e-01, -4.192175e-01),
    7: (-1.92901, 2.483229e-02, 1.459619e+00, -1.104967e+01, 4.0091e+01, -8.560863e+01, 1.14705e+02, -9.356194e+01, 4.2017e+01, -7.923677e+00),
    8: (-76.95789, 9.226352e-02, -1.10324e+00, 2.754382e+00, -3.885477e+00, 3.453212e+00, -1.946087e+00, 6.724747e-01, -1.298477e-01, 1.071949e-02),
    9: (-5.401177, -2.458615e-01, 2.464583e-01, -2.16258e-01, 1.516062e-01, -8.652785e-02, 3.730183e-02, -1.075143e-02, 1.789162e-03, -1.287755e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989734B2/embodiment-5")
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
