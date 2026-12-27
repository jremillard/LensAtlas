"""US9804361B2/embodiment-6: miniature camera lens, 4 elements, 1.535 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 7
EPD = 1.535 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.30143084, 0.8, (1.786, 44.2)),  # 1
    (2.651835012, 3.726, None),
    (-3.721671685, 2.491, (1.632, 23.42)),
    (-2.272, 0.183, None),
    (-4.250074919, 0.85, (1.531, 56.04)),  # 5
    (-4.058905193, 1.382, None),
    (INF, 2.096, None),  # 7: stop
    (4.996275327, 2.072, (1.531, 56.04)),
    (-3.302412569, 0.05, None),
    (INF, 0.85, (1.517, 64.13)),  # 10
    (INF, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.1775775, 1.416711e-03, -1.829725e-03, 3.991219e-04, -2.294006e-05, 9.315624e-08, -1e-14),
    4: (-1.030373, 1.145144e-02, -1.644609e-03, 1.87502e-04, -8.921764e-06, -2.888215e-08, -2e-14),
    5: (-273147.5, -1.568319e-02, 7.408148e-03, -5.548433e-04, -5.128645e-06, -2.4016e-10, 0.0),
    6: (-213011.1, -4.237859e-02, 1.587926e-02, -2.464646e-03, 1.380411e-04, -3.427e-11, 0.0),
    8: (-4.56231, 7.262222e-04, 6.437213e-04, -2.975514e-04, 4.738674e-06, -3.663e-11, -2e-14),
    9: (-11.95501, -1.993611e-02, 6.984479e-03, -1.158393e-03, 5.907533e-05, -1.574e-11, -2e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9804361B2/embodiment-6")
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
