"""US9857565B2/embodiment-3: camera lens, 7 elements, 4.258 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.258 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (81.38081421, 2.135, (1.517, 64.2)),  # 1
    (10.35294606, 6.457, None),
    (-92.78798953, 1.854, (1.517, 64.2)),
    (9.699387292, 3.3, None),
    (603.718031, 15.871, (1.923, 20.88)),  # 5
    (-38.67093408, 5.605, None),
    (INF, 0.213, None),  # 7: stop
    (12.95142318, 8.596, (1.497, 81.61)),
    (-10.59258829, 0.176, None),
    (-10.2758272, 0.817, (2.003, 19.32)),  # 10
    (-21.74993939, 0.361, None),
    (11.39458955, 5.366, (1.639, 44.87)),
    (-77.02360185, 2.89, None),
    (10.17998513, 2.352, (1.65, 21.4)),
    (8.62028362, 1.3, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.416, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-9.090123, 2.818727e-04, -4.13083e-05, -1.401488e-07, 1.142748e-08),
    15: (-7.836512, 1.291554e-03, -7.390155e-05, 1.130612e-06, 2.350505e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857565B2/embodiment-3")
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
