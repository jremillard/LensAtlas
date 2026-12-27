"""US10114194B2/embodiment-4: miniature camera lens, 3 elements, 2.396 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.396 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.044, None),  # 1: stop
    (2.327267435, 1.169, (1.545, 55.99)),
    (-1.28628031, 0.287, None),
    (INF, 0.0, None),
    (-0.47876464, 0.431, (1.643, 22.47)),  # 5
    (-0.909660474, 0.035, None),
    (1.28469498, 0.72, (1.545, 55.99)),
    (2.338233669, 0.358, None),
    (INF, 0.93, (1.517, 64.13)),
    (INF, 0.208, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.3742374, -9.127201e-01, 4.530149e+01, -1.206681e+03, 1.850347e+04, -1.744126e+05, 1.025588e+06, -3.668534e+06, 7.304623e+06, -6.210357e+06),
    2: (-5.074263, -3.280016e-02, 9.344954e-02, -1.476299e+00, 7.31961e+00, -6.368328e+00, -4.174505e+01, 7.574769e+01, -3.773985e+04, 2.208059e+04),
    3: (-0.5079854, -9.694687e-02, -2.529624e-01, 4.55289e-01, 1.539874e+00, -4.85352e+00, 4.516861e+00, -1.195773e+00, 3.720423e+05, -2.373458e+05),
    4: (-28.14922, -3.594178e+00, 2.268177e+01, -1.184575e+02, 4.698346e+02, -1.217379e+03, 2.177439e+03, -2.819181e+03, 2.459359e+03, -1.06762e+03),
    5: (-0.8585184, 8.702258e-01, -2.08201e+00, 7.933272e+00, -1.400856e+01, 1.228722e+01, -4.571329e+00, 3.550937e-01, 3.597368e-01, -4.002018e-02),
    6: (-0.6971269, 1.300003e-01, -5.588734e-02, 4.763078e-01, -1.945844e-01, -3.58366e-01, 3.414383e-01, -7.841846e-02, 2.157538e-02, -2.151959e-03),
    7: (-7.542044, 1.291371e-02, -7.771714e-02, -4.957582e-02, 1.965625e-01, -2.049377e-01, 9.627247e-02, -1.772355e-02, 0.0, 0.0),
    8: (-0.7130575, 3.206024e-02, -1.400937e-01, 1.12769e-01, -5.295364e-02, 1.445973e-02, -2.102671e-03, 1.205817e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10114194B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
