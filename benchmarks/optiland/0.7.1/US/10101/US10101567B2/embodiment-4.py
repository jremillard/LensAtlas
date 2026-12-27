"""US10101567B2/embodiment-4: miniature camera lens, 5 elements, 2.614 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.614 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (732.4209328, 7.58, (1.565, 58)),  # 1
    (10.59740388, 8.623, None),
    (-7.754990348, 7.854, (1.565, 58)),
    (38.27610311, 1.459, None),
    (INF, 0.912, None),  # 5: stop
    (126.2130384, 1.751, (1.565, 58)),
    (-5.609309992, 0.844, None),
    (4.843374568, 3.653, (1.565, 58)),
    (-2.677937745, 0.122, None),
    (-2.043089922, 1.333, (1.661, 20.4)),  # 10
    (-8.659224468, 0.6, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 2.879, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (43.08762, 4.233482e-05, -6.198719e-08, 1.013191e-11, 3.47524e-14),
    2: (-0.03967819, -6.798687e-05, -3.781381e-07, 3.022557e-08, -3.66273e-10),
    3: (-0.006016415, 1.295846e-03, -8.278292e-06, -7.086512e-08, 3.016557e-09),
    4: (29.07929, 6.345969e-03, 5.133929e-04, -6.49799e-05, 1.334693e-05),
    6: (-20.62468, 2.985971e-03, -2.719183e-04, 1.838259e-05, -4.493029e-07),
    7: (0.3369824, -1.584366e-03, 2.888361e-05, 1.353245e-06, 2.022072e-07),
    8: (-3.939146, 1.596285e-03, -1.837323e-04, 1.292017e-05, -6.577166e-07),
    9: (-2.512646, 1.686349e-03, 1.831776e-04, -4.474363e-05, 2.026401e-06),
    10: (-2.79773, 4.828483e-03, -1.012626e-04, -4.258509e-05, 2.724608e-06),
    11: (-50.0, 1.092722e-02, -2.593882e-04, -3.943501e-05, 2.638425e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10101567B2/embodiment-4")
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
