"""US10606033B2/table-4: miniature camera lens, 7 elements, 2.584 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.584 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (98.54233146, 8.047, (1.834, 37.16)),  # 1
    (13.03803836, 8.545, None),
    (-63.14471825, 2.816, (1.497, 81.61)),
    (11.47206375, 3.122, None),
    (49.99533973, 7.11, (1.661, 20.4)),  # 5
    (-57.4026272, 15.535, None),
    (INF, 0.276, None),  # 7: stop
    (8.224850411, 4.835, (1.565, 58)),
    (-7.681153484, 0.682, None),
    (18.6012531, 2.423, (1.661, 20.4)),  # 10
    (3.320632709, 1.376, None),
    (8.650237652, 6.075, (1.565, 58)),
    (-3.937994762, 0.05, None),
    (7.919737432, 1.981, (1.661, 20.4)),
    (4.402750994, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.9793388, 1.600884e-04, -6.75998e-07, -1.513934e-09, 8.856071e-12),
    6: (29.73766, 7.627411e-05, -9.003446e-07, 6.883603e-10, 2.075482e-11),
    8: (-1.282558, 3.434528e-04, 4.838355e-06, -7.241633e-08, 2.415549e-09),
    9: (-10.8251, 2.131522e-04, 4.028433e-06, -2.510669e-07, 2.063084e-09),
    10: (-2.713995, -1.338022e-03, -5.10315e-06, -3.450694e-07, 1.103283e-09),
    11: (-3.089713, 7.116467e-04, -4.937205e-05, 1.099474e-06, -5.600144e-09),
    12: (-8.674479, 8.630247e-04, 5.221615e-06, -6.434929e-07, 1.153576e-08),
    13: (-2.994548, -7.673225e-05, -9.294062e-07, 2.043935e-07, 9.372014e-10),
    14: (-13.84385, -3.692189e-04, -5.110795e-05, -8.617002e-07, -4.741607e-08),
    15: (-7.048734, -3.735106e-03, 7.429126e-06, 1.681013e-06, -4.2227e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606033B2/table-4")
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
