"""US9176305B2/example-10: camera lens, 6 elements, 5.92 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.92 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.4996, 1.75, (1.58913, 61.1)),  # 1
    (3.4377, 1.25, None),
    (5.0346, 2.5, (1.883, 40.8)),
    (-16.9963, 0.25, None),
    (INF, 0.7, None),  # 5: stop
    (-4.608, 0.8, (1.61396, 25.5)),
    (5.8008, 0.6065, None),
    (40.0008, 2.9942, (1.5168, 64.2)),
    (-4.834, 0.15, None),
    (4.2287, 2.85, (1.51104, 56.8)),  # 10
    (-9.6733, 1.0, None),
    (-8.8279, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.3046, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 1.7733519e-02, -5.2670746e-02, 7.9655386e-02, -5.8352795e-02, 2.2247577e-02, -3.5007665e-03),
    7: (-1.0, 7.5392427e-03, -1.3106044e-02, 8.3201966e-03, 2.1817568e-03, -2.6873985e-03, 5.7372027e-04),
    10: (-1.0, 3.0993907e-04, -1.5783426e-04, -9.0967502e-04, 6.5041123e-04, -1.983688e-04, 2.4481605e-05),
    11: (-1.0, 3.5660578e-03, -6.6485783e-03, 4.0325694e-03, -1.7658254e-03, 3.8667791e-04, -2.8103141e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176305B2/example-10")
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
