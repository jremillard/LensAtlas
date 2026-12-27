"""US8780459B2/embodiment-2: miniature camera lens, 5 elements, 2.8 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.8 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.742, 0.384, (1.544, 55.9)),  # 1
    (-6.0, -0.034, None),
    (INF, 0.131, None),  # 3: stop
    (-2.015, 0.289, (1.64, 23.3)),
    (-1.951, 0.351, None),  # 5
    (-1.352, 0.26, (1.64, 23.3)),
    (-100.0, 0.056, None),
    (-15.658, 1.012, (1.544, 55.9)),
    (-0.624, 0.183, None),
    (-100.0, 0.419, (1.53, 55.8)),  # 10
    (0.767, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.237, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-11.177, 1.7638e-01, -3.4076e-01, -1.4516e-01, -3.4946e-01, -1.4404e-01, 8.3173e-02),
    2: (-47.81, -9.2084e-02, -3.5462e-01, 8.6057e-02, 1.7139e-01, -3.636e-01, 1.53e-01),
    4: (-13.505, 1.9458e-02, -1.6468e-01, 6.1606e-01, -4.5623e-01, 1.3753e+00, -6.9235e-01),
    5: (-3.6274, 7.5413e-02, -1.7745e-02, -4.6645e-01, 9.2963e-01, 3.9895e-01, -5.6945e-02),
    6: (-2.0912, -4.1035e-01, -6.3283e-01, 4.0667e-01, 9.5642e-01, 2.9805e-01, 0.0),
    7: (-50.0, -1.7344e-01, -1.1176e-01, 1.7497e-01, -1.4077e-02, -7.9616e-04, 0.0),
    8: (10.0, -4.2851e-02, 1.0352e-01, -2.3598e-01, 2.9169e-01, -1.6633e-01, 3.5321e-02),
    9: (-2.9275, -2.8056e-01, 2.1684e-01, -1.2581e-01, 7.5346e-02, -1.5375e-02, -7.1942e-04),
    10: (-50.0, -3.1302e-02, -2.6367e-02, 1.2215e-02, -9.1331e-04, -1.5748e-04, 1.8641e-05),
    11: (-6.5971, -5.8489e-02, 1.4345e-02, -5.3865e-03, 1.5578e-03, -2.5328e-04, 1.6549e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780459B2/embodiment-2")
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
