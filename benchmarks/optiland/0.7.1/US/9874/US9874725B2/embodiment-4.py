"""US9874725B2/embodiment-4: miniature camera lens, 7 elements, 6.098 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.098 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.02901967, 0.883, (1.583, 30.2)),  # 1
    (5.246069427, 1.629, None),
    (INF, -0.058, None),  # 3: stop
    (7.104154172, 1.313, (1.565, 58)),
    (-20.70038221, 0.233, None),  # 5
    (11.82227796, 0.928, (1.565, 58)),
    (-16.55207988, 0.506, None),
    (-4.256687609, 0.2, (1.661, 20.4)),
    (-8.016165402, 0.47, None),
    (4.918673914, 0.961, (1.565, 58)),  # 10
    (55.35325425, 1.232, None),
    (8.053253699, 0.417, (1.661, 20.4)),
    (-20.35556605, 1.147, None),
    (-3.893600597, 0.667, (1.661, 20.4)),
    (11.26565702, 0.5, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.757, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (7.649097, 8.454628e-03, -6.379313e-04, 5.816508e-05, -3.304082e-06),
    2: (-9.244915, 2.416371e-02, -7.055577e-04, 1.940041e-04, 2.330208e-05),
    4: (-18.61176, 6.363843e-03, -9.554923e-04, 1.033005e-04, -8.035515e-06),
    5: (23.38438, -1.592241e-02, 1.793967e-03, -1.454486e-04, 7.183543e-06),
    6: (-51.0, -1.214596e-02, -2.745708e-04, 2.210746e-04, -1.43723e-05),
    7: (3.118728, -4.956561e-03, -2.663869e-03, 2.036983e-04, 2.171032e-06),
    8: (-0.0017993, -6.118203e-04, -2.045574e-03, 7.001573e-05, 2.698802e-05),
    9: (-3.954123, -1.405816e-02, 7.715306e-04, -1.938468e-05, 5.991908e-06),
    10: (-12.73206, -3.35182e-04, -2.907443e-05, -2.355181e-05, 6.026835e-07),
    11: (49.0, -2.511177e-03, 8.80714e-05, -2.943358e-05, 9.971794e-07),
    12: (-19.00748, -6.879697e-03, -6.644405e-04, -2.561903e-05, -1.595464e-06),
    13: (24.33818, -1.990373e-03, -1.039139e-04, -7.707475e-06, 1.061164e-06),
    14: (-1.6840666, 1.773528e-03, 2.936616e-04, -2.000727e-05, -7.266601e-07),
    15: (-35.78191, -8.249557e-04, -8.358735e-05, 3.008132e-06, -7.796705e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874725B2/embodiment-4")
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
