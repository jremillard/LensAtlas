"""US9729771B2/embodiment-2: miniature camera lens, 3 elements, 2.444 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 2.444 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.89924675, 0.484, (1.535, 56.07)),  # 1
    (2.585477666, 0.092, None),
    (INF, 0.352, None),  # 3: stop
    (-1.306912418, 0.35, (1.636, 23.89)),
    (-1.974163721, 0.248, None),  # 5
    (1.031227636, 0.505, (1.535, 56.07)),
    (0.988319997, 0.116, None),
    (INF, 0.21, None),
    (INF, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.421557, -1.00375e-01, 3.05782e-01, -1.4751e+00, -7.63415e-01, 1.64877e+01, -3.94093e+01, 2.52419e+01),
    2: (11.7788, -1.32434e-01, 3.0903e+00, -5.75916e+01, 5.63846e+02, -2.99356e+03, 7.96284e+03, -8.26865e+03),
    4: (-0.0847497, -6.4665e-01, -3.03937e+00, 4.99637e+01, -3.82239e+02, 1.49546e+03, -2.7478e+03, 1.44313e+03),
    5: (-3.75159, -1.65578e+00, 5.8873e+00, -1.68301e+01, 2.75295e+01, -6.55406e+00, -2.71039e+01, 1.87183e+01),
    6: (-12.2013, -8.26318e-01, 5.09889e-01, 3.05388e-01, -3.18573e-01, -9.9716e-02, 1.72775e-01, -4.67886e-02),
    7: (-5.46535, -4.71291e-01, 4.21003e-01, -3.14347e-01, 1.42937e-01, -2.6997e-02, -3.80345e-03, 1.82731e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9729771B2/embodiment-2")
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
