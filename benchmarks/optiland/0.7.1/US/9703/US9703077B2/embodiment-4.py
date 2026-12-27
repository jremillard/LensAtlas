"""US9703077B2/embodiment-4: miniature camera lens, 5 elements, 3.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.23 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (93.73224, 1.824528, (1.697638, 53.0772)),  # 1
    (4.4537, 5.719102, None),
    (-71.2983, 3.346018, (1.6425, 22.465)),
    (-8.55674, 4.819388, None),
    (INF, 0.411043, None),  # 5: stop
    (-2.74745, 0.406332, (1.6425, 22.465)),
    (68.4162, 0.106082, None),
    (2.84484, 1.947973, (1.5441, 56.09)),
    (-4.33717, 0.307257, None),
    (18.93412, 0.57308, (1.546532, 57.5857)),  # 10
    (-101.224, 0.7, None),
    (INF, 0.7, (1.517, 64.13)),
    (INF, 6.21241, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (46.693935, 4.06362e-05, 4.1047e-05, -2.69447e-06, 1.08908e-07),
    4: (-5.016332, -4.00507e-04, 2.26486e-05, -2.13401e-06, 7.98074e-08),
    6: (-14.936156, 1.47864e-03, 1.20235e-03, -1.84135e-03, 4.04775e-04),
    7: (42.930859, 1.81044e-02, -4.626e-03, 1.57706e-04, 5.13214e-05),
    8: (-14.690642, 4.33249e-03, -1.48243e-03, 1.03019e-04, -9.62253e-06),
    9: (0.037961, -1.10035e-03, 1.33296e-04, 1.00135e-05, -9.15092e-06),
    10: (10.155042, 4.34032e-04, -1.74887e-04, 3.18148e-05, -1.61547e-06),
    11: (1065.289019, 2.09979e-04, -2.87681e-04, 5.27868e-05, -3.16604e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9703077B2/embodiment-4")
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
