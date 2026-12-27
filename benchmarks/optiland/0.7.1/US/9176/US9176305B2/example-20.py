"""US9176305B2/example-20: camera lens, 6 elements, 5.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.4939, 1.75, (1.7725, 49.6)),  # 1
    (3.6111, 1.25, None),
    (4.7139, 2.5, (1.834, 37.2)),
    (-16.9989, 0.25, None),
    (INF, 0.7, None),  # 5: stop
    (-6.522, 0.8, (1.63355, 23.6)),
    (5.8725, 0.5, None),
    (40.0006, 2.95, (1.5168, 64.2)),
    (-4.6242, 0.15, None),
    (4.2588, 3.5, (1.51104, 56.8)),  # 10
    (-16.6843, 1.0, None),
    (-8.7938, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.0538, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 7.2390437e-03, -4.6283514e-02, 6.6392069e-02, -5.1487038e-02, 2.0859023e-02, -3.3740349e-03),
    7: (-1.0, -3.0276571e-03, -9.3718389e-03, 4.7778112e-03, -6.4064575e-04, 4.0638349e-04, -1.0699402e-04),
    10: (-1.0, -1.4962326e-04, 3.4477491e-05, -1.1486513e-03, 7.0278537e-04, -1.7952806e-04, 1.6975985e-05),
    11: (-1.0, 3.2036726e-03, -6.3095606e-03, 3.6878379e-03, -1.7425956e-03, 3.8965389e-04, -3.0648549e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176305B2/example-20")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
