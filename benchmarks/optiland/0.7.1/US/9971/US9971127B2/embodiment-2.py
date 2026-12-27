"""US9971127B2/embodiment-2: camera lens, 7 elements, 3.564 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.564 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (81.26661295, 7.298, (1.723, 37.96)),  # 1
    (12.80057917, 8.737, None),
    (-47.01547062, 2.713, (1.54, 59.46)),
    (10.96331907, 4.87, None),
    (-49.73416268, 13.867, (2.003, 19.32)),  # 5
    (-24.82210772, 14.233, None),
    (INF, -1.398, None),  # 7: stop
    (12.66765795, 3.491, (1.565, 58)),
    (-17.92107944, 3.21, None),
    (-37.35459919, 0.786, (2.003, 19.32)),  # 10
    (15.61403391, 3.269, None),
    (28.43288407, 6.271, (1.497, 81.61)),
    (-13.36462224, 0.05, None),
    (9.405612213, 10.0, (1.565, 58)),
    (36.44028077, 1.3, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.999, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-2.087497, 6.74305e-05, -1.015201e-07, -2.069615e-09, 3.483293e-12),
    9: (-9.006424, -8.398295e-05, 1.769062e-06, -2.620873e-08, 1.829963e-10),
    14: (-0.3596676, 2.582157e-05, 8.225359e-07, -7.975991e-09, 1.339976e-10),
    15: (-25.01625, 6.675425e-04, -4.72393e-06, 4.032167e-07, -2.321706e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9971127B2/embodiment-2")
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
