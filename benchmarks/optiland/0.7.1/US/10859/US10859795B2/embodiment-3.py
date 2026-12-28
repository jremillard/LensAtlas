"""US10859795B2/embodiment-3: wide-angle lens, 6 elements, 1.333 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.333 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.15, 0.548, (1.729, 54.68)),  # 1
    (2.994, 1.944, None),
    (-6.087, 1.04, (1.531, 55.839)),
    (1.768, 0.805, None),
    (4.128, 1.467, (1.714, 29.666)),  # 5
    (-4.128, 0.789, None),
    (INF, 0.088, None),  # 7: stop
    (-18.799, 0.843, (1.531, 55.839)),
    (-1.79, 0.112, None),
    (-1.592, 0.492, (1.661, 20.373)),  # 10
    (8.153, 0.11, None),
    (2.182, 1.767, (1.531, 55.839)),
    (-2.098, 0.4, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.1, None),  # 15
    (INF, 0.4, (1.517, 64.17)),
    (INF, 2.388, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -1.9139e-04, 2.2645e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-0.8972752, 5.787148e-03, 1.585869e-03, 0.0, 0.0, 0.0, 0.0),
    8: (105.4957, -4.490435e-02, -1.2592272e-02, 1.5978017e-02, -3.844068e-02, 0.0, 0.0),
    9: (0.1289416, -3.133156e-02, -1.4734e-03, -1.787063e-02, 4.129583e-03, 0.0, 0.0),
    10: (-1.510921, 4.1795136e-02, -6.9707006e-02, 3.004172e-03, 7.601312e-03, 0.0, 0.0),
    11: (-519.4404, -3.40789e-03, 7.928762e-03, -1.180959e-03, -1.86297e-03, 0.0, 0.0),
    12: (-20.16761, -1.12502e-03, -1.007733e-02, 2.5756216e-02, -1.537442e-02, 4.196863e-03, -4.7823e-04),
    13: (0.0, 1.2505667e-02, -2.067933e-03, 6.025604e-03, -3.42719e-03, 1.391414e-03, -1.8973e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10859795B2/embodiment-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
