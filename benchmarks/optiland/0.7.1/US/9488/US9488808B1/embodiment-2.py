"""US9488808B1/embodiment-2: miniature camera lens, 6 elements, 6.18 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.18 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.684, 0.909, (1.544, 55.9)),  # 1
    (-28.657, 0.032, None),
    (64.812, 0.23, (1.65, 21.4)),
    (3.456, 0.118, None),
    (INF, 0.206, None),  # 5: stop
    (417.693, 0.46, (1.65, 21.4)),
    (-13.801, 0.193, None),
    (-3.808, 0.385, (1.535, 55.7)),
    (-35.505, 0.35, None),
    (4.183, 0.34, (1.614, 25.6)),  # 10
    (5.456, 1.504, None),
    (-2.674, 0.44, (1.535, 55.7)),
    (-6.927, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.266, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.9943, 1.5145e-01, -9.3675e-02, 6.3668e-02, -2.7898e-02, 3.9576e-03, -2.6528e-04, 0.0),
    2: (-90.0, -1.1312e-01, 3.4248e-01, -5.1941e-01, 4.064e-01, -1.6201e-01, 2.5828e-02, 0.0),
    3: (-88.996, -1.5699e-01, 5.3595e-01, -7.5985e-01, 6.1262e-01, -2.6037e-01, 4.5528e-02, 0.0),
    4: (8.0345, -1.258e-01, 3.549e-01, -3.7679e-01, 2.315e-01, 9.7626e-02, -1.3744e-01, 0.0),
    6: (-90.0, -1.3534e-01, 2.0289e-01, -2.1876e-02, 1.3152e-02, -1.6879e-03, -2.2607e-02, 0.0),
    7: (-43.529, -1.9104e-01, 3.2045e-01, -1.5352e-01, -6.2343e-02, 2.3727e-01, -1.3464e-01, 0.0),
    8: (-12.959, -1.9982e-01, 4.826e-01, -5.5778e-01, 2.7871e-01, 3.548e-02, -5.131e-02, 0.0),
    9: (90.0, -1.1381e-01, 4.1034e-01, -5.5611e-01, 4.0286e-01, -1.5224e-01, 2.535e-02, 0.0),
    10: (-15.7, -1.9679e-01, 1.7804e-01, -9.3912e-02, 2.6458e-02, -3.1006e-03, -3.8691e-04, 0.0),
    11: (-45.303, -1.2469e-01, 9.4998e-02, -5.5372e-02, 3.3669e-02, -1.5099e-02, 3.5313e-03, -3.3755e-04),
    12: (0.15424, -1.0845e-01, 1.0688e-01, -6.1194e-02, 1.9178e-02, -2.9566e-03, 1.9342e-04, -2.3921e-06),
    13: (-13.68, -1.2308e-01, 9.0671e-02, -4.0523e-02, 9.7491e-03, -1.198e-03, 4.7253e-05, 2.1772e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488808B1/embodiment-2")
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
