"""US9989738B2/embodiment-5: camera lens, 7 elements, 3.203 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.203 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.96097171, 1.969, (1.497, 81.61)),  # 1
    (10.39599694, 6.146, None),
    (-229.3410195, 1.904, (1.497, 81.61)),
    (6.98673679, 3.623, None),
    (264.1626899, 17.991, (1.497, 81.61)),  # 5
    (-12.23887589, 0.548, None),
    (INF, -0.033, None),  # 7: stop
    (7.45194832, 6.733, (1.565, 58)),
    (-12.17704173, 0.92, None),
    (-97.08479942, 1.175, (1.65, 21.4)),  # 10
    (3.997636806, 0.347, None),
    (7.372512473, 4.836, (1.565, 58)),
    (-6.497106817, 0.672, None),
    (8.655647819, 1.599, (1.65, 21.4)),
    (7.051309567, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.269, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.9643296, 3.055168e-04, 1.712946e-06, 1.610786e-07, -4.083384e-09),
    9: (-34.36577, 2.552648e-04, -1.062064e-05, 1.410686e-08, -5.601852e-08),
    10: (50.0, -2.887487e-03, 5.453217e-05, -2.492231e-06, -7.705239e-08),
    11: (-4.006761, 1.498084e-04, 1.112795e-05, -1.03689e-06, -4.043957e-09),
    12: (-4.36359, 7.930885e-04, 3.395835e-05, -3.079624e-06, 8.110774e-08),
    13: (-0.6719681, -1.539691e-03, 2.056582e-04, -1.133207e-05, 2.683195e-07),
    14: (-17.04969, -2.281472e-03, -1.044372e-04, 7.86639e-06, -4.598509e-07),
    15: (-3.156108, -3.065258e-03, -9.033167e-05, 3.455927e-06, -3.608018e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989738B2/embodiment-5")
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
