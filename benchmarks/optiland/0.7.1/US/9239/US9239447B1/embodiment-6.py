"""US9239447B1/embodiment-6: miniature camera lens, 6 elements, 3.91 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.105, None),  # 1: stop
    (2.673, 0.6, (1.544, 55.9)),
    (13.824, 0.341, None),
    (86.607, 0.63, (1.544, 55.9)),
    (-3.8, 0.386, None),  # 5
    (-1.259, 0.243, (1.639, 23.5)),
    (-2.366, 0.05, None),
    (-2.618, 0.25, (1.639, 23.5)),
    (-5.735, 0.05, None),
    (2.633, 1.05, (1.544, 55.9)),  # 10
    (-122.572, 0.05, None),
    (1.607, 0.965, (1.583, 30.2)),
    (1.474, 0.9, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.186, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.60263, -2.3606e-02, -3.8197e-03, -4.6795e-02, 7.6293e-02, -6.6167e-02, -4.9707e-03, 1.9535e-02),
    3: (84.55, -5.3745e-02, -3.9427e-02, 5.0638e-03, -2.0026e-02, 2.9834e-03, 7.2619e-03, -2.7633e-03),
    4: (99.0, -6.1838e-02, -3.3129e-02, -1.6296e-02, -2.2223e-02, 1.6078e-02, 1.7733e-03, -1.9365e-03),
    5: (2.4541, -6.2438e-02, -3.8979e-02, 1.3145e-02, -1.2663e-02, 1.2083e-02, -4.7237e-03, 3.6483e-04),
    6: (-1.0559, -1.72e-01, 3.2713e-01, -6.2668e-01, 8.8501e-01, -7.1297e-01, 2.9198e-01, -4.6815e-02),
    7: (-1.7389, 1.6149e-02, -6.4404e-02, 1.0018e-01, -6.7568e-02, 2.0598e-02, -3.3138e-03, 4.6998e-04),
    8: (-27.912, -2.8042e-03, 1.053e-02, -8.0679e-03, 1.554e-03, -6.9879e-05, -3.3567e-05, -1.0978e-05),
    9: (-8.4729, -6.2724e-02, 4.916e-02, -2.6157e-02, 1.3673e-02, -3.9984e-03, 4.4361e-04, -4.7093e-06),
    10: (-1.1832, -1.3055e-02, -1.2125e-02, 6.7477e-03, -1.9855e-03, 3.0291e-04, -2.0248e-05, 1.6358e-07),
    11: (-99.0, 9.2739e-02, -5.5598e-02, 1.7749e-02, -3.5709e-03, 4.4294e-04, -3.0431e-05, 8.6741e-07),
    12: (-1.5273, -7.5045e-02, -4.719e-04, 2.2701e-03, -1.1693e-04, -3.0858e-05, 3.8407e-06, -1.2704e-07),
    13: (-1.8254, -6.5561e-02, 1.2037e-02, -1.4549e-03, 1.0343e-04, -3.198e-06, -1.687e-09, 1.1475e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9239447B1/embodiment-6")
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
