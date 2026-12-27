"""US10268020B2/embodiment-3: camera lens, 5 elements, 3.498 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.498 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (105.9347697, 17.76, (1.517, 64.2)),  # 1
    (8.954577676, 4.124, None),
    (-51.37081776, 1.497, (1.497, 81.61)),
    (6.298648331, 10.955, None),
    (9.750645536, 6.643, (1.565, 58)),  # 5
    (-12.03407742, -0.336, None),
    (INF, 1.465, None),  # 7: stop
    (6.963791769, 2.544, (1.497, 81.61)),
    (-7.745456258, 0.059, None),
    (-16.99592341, 0.875, (1.661, 20.4)),  # 10
    (11.44332153, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 5.021, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.278673, -1.872399e-04, -5.297212e-06, -4.020599e-07, 1.384875e-08),
    6: (2.526516, 1.095907e-04, -2.400002e-07, 3.962028e-07, 1.978191e-08),
    10: (-40.68333, -1.471334e-03, -1.082003e-05, -2.957723e-07, -3.201394e-08),
    11: (8.012238, 8.278217e-04, -1.050636e-04, 8.047023e-06, -6.068622e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10268020B2/embodiment-3")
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
