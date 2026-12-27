"""US9429735B2/embodiment-6: miniature camera lens, 4 elements, 6.3 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.3 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.945, 1.103, (1.544, 55.9)),  # 1
    (98.676, -0.042, None),
    (INF, 0.84, None),  # 3: stop
    (51.239, 2.0, (1.639, 23.5)),
    (3.033, 0.49, None),  # 5
    (7.158, 2.0, (1.544, 55.9)),
    (-1.599, 0.27, None),
    (3.445, 0.635, (1.535, 55.7)),
    (1.167, 1.0, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.901, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.6346, 1.4715e-03, -1.7501e-03, 7.7926e-04, -2.9429e-04, 0.0, 0.0),
    2: (99.0, -1.7474e-02, 9.5181e-04, -5.6877e-04, -3.7096e-05, 0.0, 0.0),
    4: (0.0, -3.5253e-02, 2.3705e-03, -2.5739e-03, 2.4743e-03, -1.2041e-03, 2.1731e-04),
    5: (-3.2018, -2.4122e-02, -1.0923e-03, 1.5981e-03, -4.4353e-04, 4.6611e-05, 2.5995e-06),
    6: (1.2598, -5.5214e-03, -9.8415e-03, 3.1703e-03, -1.213e-03, 3.5753e-04, -3.3714e-05),
    7: (-1.9862, 2.2127e-02, -1.7334e-02, 5.4438e-03, -1.0907e-03, 1.2282e-04, -3.3257e-06),
    8: (-34.65, -3.4418e-02, -4.8108e-04, 1.9909e-03, -3.3684e-04, 1.8141e-05, 0.0),
    9: (-4.3049, -4.8647e-02, 9.602e-03, -1.5029e-03, 1.5282e-04, -7.0055e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429735B2/embodiment-6")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
