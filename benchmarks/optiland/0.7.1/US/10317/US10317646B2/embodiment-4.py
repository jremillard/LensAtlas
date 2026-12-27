"""US10317646B2/embodiment-4: wide-angle lens, 6 elements, 2.03 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.03 / 2.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.033, 0.437, (1.545, 56.1)),  # 1
    (1.438, 0.294, None),
    (1.234, 0.419, (1.584, 28.2)),
    (2.02, 0.378, None),
    (INF, 0.005, None),  # 5: stop
    (4.874, 0.575, (1.544, 56)),
    (-1.659, 0.224, None),
    (-8.454, 0.642, (1.544, 56)),
    (-1.207, 0.165, None),
    (-0.541, 0.302, (1.66, 20.4)),  # 10
    (-0.952, 0.172, None),
    (1.403, 1.037, (1.544, 56)),
    (1.759, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.44, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.80586, 6.0767e-02, -1.7037e-02, 4.5125e-03, -7.0316e-04, 5.4062e-05, 0.0, 0.0),
    2: (-0.68197, -1.8668e-01, 1.7613e-01, -7.7048e-02, 2.9967e-02, -8.0419e-03, 0.0, 0.0),
    3: (-1.8665, -1.2231e-01, 9.5596e-02, 2.5056e-01, -1.7343e-01, -3.6854e-02, 0.0, 0.0),
    4: (-0.31239, 2.1357e-01, -7.2555e-01, 5.5988e+00, -1.2312e+01, 1.1478e+01, 0.0, 0.0),
    6: (-18.919, 9.8535e-03, -1.6774e-01, 7.0381e-01, -2.463e+00, 2.0611e+00, 0.0, 0.0),
    7: (-0.10782, -1.8513e-01, 2.6465e-02, -3.7936e-01, 8.6945e-01, -1.1611e+00, 0.0, 0.0),
    8: (-90.0, -2.5632e-01, 2.1224e-01, -2.6678e-01, -5.7888e-02, 1.0398e+00, -1.7667e+00, 9.1694e-01),
    9: (-0.47654, -1.3866e-01, 1.2454e+00, -3.3237e+00, 3.5526e+00, -1.4539e+00, -1.2393e-01, 1.936e-01),
    10: (-1.0289, 1.2966e+00, -1.0609e+00, -9.7385e-01, 2.548e+00, -2.357e+00, 1.0896e+00, -1.9375e-01),
    11: (-1.1152, 6.4955e-01, -4.9352e-01, 1.0723e-01, 7.6851e-02, -5.6787e-02, 1.4481e-02, -1.3895e-03),
    12: (-0.70703, -2.7511e-01, 1.4487e-01, -7.0485e-02, 2.278e-02, -4.3133e-03, 4.3387e-04, -1.8117e-05),
    13: (-1.3215, -1.0389e-01, 3.4848e-02, -9.8815e-03, 2.0009e-03, -2.7813e-04, 2.2936e-05, -8.0435e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10317646B2/embodiment-4")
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
