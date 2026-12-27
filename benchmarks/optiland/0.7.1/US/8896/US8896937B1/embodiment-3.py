"""US8896937B1/embodiment-3: miniature camera lens, 4 elements, 1.36 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.36 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.015, None),  # 1: stop
    (1.461, 0.389, (1.544, 55.9)),
    (-1.028, 0.162, None),
    (-0.465, 0.2, (1.634, 23.8)),
    (-0.892, 0.03, None),  # 5
    (-1.006, 0.327, (1.544, 55.9)),
    (-0.591, 0.03, None),
    (0.482, 0.22, (1.544, 55.9)),
    (0.37, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.268, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.6662, -6.6618e-01, 5.4429e+00, -8.9886e+01, 1.9732e+02, 0.0, 0.0, 0.0),
    3: (-5.0331, -1.9616e+00, -1.8412e+00, 1.3897e+01, -1.2404e+02, 4.7961e+02, 0.0, 0.0),
    4: (-12.165, -1.2488e+01, 1.4117e+02, -1.0931e+03, 5.1469e+03, -1.2079e+04, 1.0844e+04, 0.0),
    5: (-21.728, 7.4357e-01, -1.8092e+01, 1.37e+02, -5.696e+02, 1.1588e+03, -8.4383e+02, 0.0),
    6: (0.98523, 7.1104e+00, -5.9925e+01, 3.3556e+02, -1.2327e+03, 2.8809e+03, -3.9373e+03, 2.4258e+03),
    7: (-4.8872, -2.4021e+00, 2.6215e+01, -1.6375e+02, 6.0819e+02, -1.2467e+03, 1.3349e+03, -5.9596e+02),
    8: (-5.2498, 2.5747e-01, -4.5027e+00, 1.1399e+01, -1.3277e+01, 7.7493e+00, 1.9428e+00, 7.6332e-02),
    9: (-3.1783, -4.917e-01, -3.6422e-01, 1.9699e+00, -3.0615e+00, 2.5809e+00, -1.1949e+00, 2.3454e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8896937B1/embodiment-3")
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
