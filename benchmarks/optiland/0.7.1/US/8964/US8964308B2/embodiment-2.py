"""US8964308B2/embodiment-2: miniature camera lens, 5 elements, 3.6 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.6 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.001, None),  # 1: stop
    (4.543, 0.838, (1.544, 55.9)),
    (-1.742, 0.151, None),
    (-45.662, 0.23, (1.65, 21.4)),
    (2.885, 0.588, None),  # 5
    (-5.769, 0.392, (1.544, 55.9)),
    (-2.48, 0.284, None),
    (-0.872, 0.28, (1.65, 21.4)),
    (-1.102, 0.088, None),
    (1.461, 0.946, (1.535, 56.3)),  # 10
    (1.105, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-16.869, -5.6025e-02, -4.7769e-02, -4.1609e-02, -5.1174e-02, 1.448e-01, -1.3863e-01, 0.0),
    3: (-6.212, -1.6437e-01, 6.738e-02, -5.2712e-02, -1.4612e-02, 3.1936e-02, -1.6681e-02, 0.0),
    4: (-70.0, -1.0276e-01, 1.1481e-01, 2.3018e-02, -8.9465e-02, 6.9856e-02, -1.953e-02, 0.0),
    5: (-19.54, -3.3913e-02, -2.8809e-02, 1.6042e-01, -2.3609e-01, 1.7294e-01, -4.9026e-02, 0.0),
    6: (-6.1519, -7.2158e-02, -4.4879e-02, -2.0486e-02, -9.0022e-03, 8.5886e-03, 6.4189e-02, -3.6022e-02),
    7: (1.6386, -3.2871e-02, -4.2346e-02, 1.5883e-02, 2.8732e-02, -4.2298e-03, -1.0742e-03, -1.365e-03),
    8: (-4.6571, -8.2801e-02, -3.2898e-02, 1.1844e-01, -4.5878e-02, -5.5154e-03, 2.8356e-03, -9.9861e-05),
    9: (-0.66918, 1.4368e-01, -5.0438e-02, 1.6954e-02, 9.2086e-03, -2.6803e-03, -2.2884e-03, 8.6101e-04),
    10: (-12.892, -1.0867e-01, 5.7136e-02, -4.2967e-02, 2.1405e-02, -5.7943e-03, 8.2591e-04, -4.9856e-05),
    11: (-5.0252, -5.1756e-02, 2.2054e-02, -8.9108e-03, 2.3408e-03, -3.7739e-04, 3.341e-05, -1.2457e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8964308B2/embodiment-2")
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
