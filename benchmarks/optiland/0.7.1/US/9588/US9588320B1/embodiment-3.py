"""US9588320B1/embodiment-3: miniature camera lens, 6 elements, 2.465 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.465 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.03346755, 1.361, (1.497, 81.61)),  # 1
    (7.080166733, 3.452, None),
    (21.57315989, 1.241, (1.565, 58)),
    (3.352706221, 2.381, None),
    (11.50202447, 9.858, (2.003, 19.32)),  # 5
    (9.563819405, 0.161, None),
    (INF, -0.063, None),  # 7: stop
    (10.29883571, 2.175, (1.565, 58)),
    (-5.532072655, 0.05, None),
    (8.11917442, 2.839, (1.565, 58)),  # 10
    (-14.44016567, 2.451, None),
    (5.371272526, 2.316, (1.65, 21.4)),
    (6.014934648, 0.7, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.227, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.8195718, -1.32598e-05, -2.112071e-06, -6.328691e-08, -5.871e-11),
    4: (-0.5688209, 9.593373e-05, -4.373967e-05, 4.055646e-07, -1.636916e-07),
    8: (-17.64587, -1.779197e-03, -1.872811e-04, -6.426439e-05, 9.550148e-07),
    9: (2.567979, 2.591706e-04, 2.262367e-05, -7.991506e-07, 6.764353e-07),
    10: (-2.47389, -2.143595e-04, 2.139881e-05, -6.463125e-07, -1.103405e-07),
    11: (5.795397, -1.8231e-03, 4.687521e-05, -1.739954e-06, -3.340022e-08),
    12: (-4.261439, -1.445403e-03, -1.829623e-04, -1.048651e-05, -4.245459e-07),
    13: (-2.712638, -1.528489e-03, -1.042897e-04, -3.059272e-06, 1.466901e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588320B1/embodiment-3")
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
