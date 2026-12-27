"""US10429617B2/embodiment-4: miniature camera lens, 7 elements, 2.064 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.064 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.53447921, 4.124, (1.544, 55.96)),  # 1
    (5.263229504, 23.745, None),
    (-21.51525988, 18.656, (1.643, 22.47)),
    (-13.56957686, 4.876, None),
    (INF, 0.343, None),  # 5: stop
    (8.554820608, 2.809, (1.535, 56.27)),
    (-9.786262172, 0.342, None),
    (-44.5469329, 0.616, (1.643, 22.47)),
    (5.895002363, 0.293, None),
    (8.392751596, 3.147, (1.515, 56.55)),  # 10
    (-6.115216573, 0.376, None),
    (-1729.883311, 1.838, (1.535, 56.27)),
    (-7.716783391, 0.091, None),
    (-6.686688932, 1.316, (1.643, 22.47)),
    (21.05110031, 1.427, None),  # 15
    (INF, 1.4, (1.517, 64.2)),
    (INF, 0.63, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.144919, 3.981178e-06, -5.992197e-09, 3.208489e-12, -5.289532e-16, 0.0, 0.0, 0.0),
    2: (-0.7439435, -9.249747e-05, 1.876441e-06, -1.782602e-08, 8.348408e-11, 4.481081e-16, 5.717669e-19, -8.428184e-26),
    3: (0.0, -4.349916e-05, 5.393777e-07, -2.362062e-09, 7.742211e-12, 9.980991e-16, 1.191758e-17, -1.041126e-22),
    4: (0.0, 2.412592e-04, -1.519737e-06, 1.266744e-08, 2.871548e-11, 4.805442e-18, -2.703658e-23, -1.391449e-26),
    6: (0.0, -1.732476e-04, -1.097182e-04, 5.5114e-06, -1.072749e-06, -1.406645e-20, -1.360842e-23, -1.316668e-26),
    7: (0.0, -3.947705e-04, -3.88578e-04, 2.261994e-05, -4.715376e-07, -1.406764e-20, -1.360833e-23, -1.316668e-26),
    8: (0.0, -3.308776e-03, -1.883133e-04, 2.739773e-05, -3.94969e-07, -1.406373e-20, -1.360839e-23, -1.316668e-26),
    9: (0.0, -2.939057e-03, 1.106139e-04, -1.72477e-06, 8.046555e-08, -1.412767e-20, -1.36083e-23, -1.316664e-26),
    10: (0.0, 5.904739e-04, -4.281294e-05, -1.874717e-06, 1.095486e-07, -1.402967e-20, -1.360894e-23, -1.316671e-26),
    11: (0.0, 9.466373e-04, 7.435523e-07, -7.201091e-07, -1.668696e-07, -1.418108e-20, -1.360795e-23, -1.316671e-26),
    12: (0.0, -1.290595e-03, -1.11335e-04, -8.382663e-07, -3.136065e-07, -1.384221e-20, -1.36096e-23, -1.316664e-26),
    13: (0.0, 6.697023e-04, -2.082291e-05, -2.584169e-06, 2.605896e-09, -1.544314e-20, -1.360783e-23, -1.316655e-26),
    14: (0.0, 1.709755e-03, 1.951018e-05, -8.318326e-07, -7.022381e-08, -1.189312e-20, -1.360658e-23, -1.316417e-26),
    15: (0.0, -6.35706e-04, 5.93622e-06, -1.558935e-07, -1.754513e-09, -2.037193e-20, -1.385171e-23, -1.316537e-26),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10429617B2/embodiment-4")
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
