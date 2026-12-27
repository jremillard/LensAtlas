"""US8780460B2/embodiment-7: miniature camera lens, 5 elements, 1.9 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.9 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.051, None),  # 1: stop
    (1.136, 0.275, (1.535, 55.7)),
    (2.353, 0.09, None),
    (1.192, 0.173, (1.634, 23.8)),
    (1.151, 0.146, None),  # 5
    (-6.452, 0.506, (1.535, 55.7)),
    (-0.519, 0.07, None),
    (-0.407, 0.26, (1.634, 23.8)),
    (-0.63, 0.035, None),
    (0.945, 0.34, (1.535, 55.7)),  # 10
    (0.514, 0.4, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.072538, -7.043e-02, 6.2522e-01, -5.6964e+00, 1.653e+01, -3.9358e+01, -3.3652e+00, 0.0),
    3: (-29.115, -8.2254e-01, 7.0715e-01, -4.1985e+00, -9.8326e+00, -5.9881e+00, -1.0997e+01, 0.0),
    4: (-4.0355, -1.4653e+00, -1.5953e+00, -2.5232e+00, 1.073e+01, -8.8228e+01, -1.7784e+01, 0.0),
    5: (-2.734, -7.1558e-01, -2.5158e+00, 5.2723e+00, 7.7263e+00, -6.3109e+01, 3.3553e+01, 1.2556e+02),
    6: (-21.78, -2.6246e-01, -1.5957e+00, 4.2907e+00, -7.5131e+00, 1.1683e+01, 5.6101e+01, -9.7455e+01),
    7: (-1.331, 2.4214e-01, -9.4477e-01, 2.0795e+00, -5.9593e+00, 5.8606e+00, 1.1484e+01, 8.0803e+00),
    8: (-2.6656, 3.7238e-01, 1.4517e-01, 3.2541e+00, -1.9746e+01, 3.9544e+01, -3.4195e+01, 4.5428e+00),
    9: (-4.3313, -5.5351e-02, 1.8656e+00, -5.0195e+00, 8.7785e+00, -8.7128e+00, 3.442e+00, -3.6948e-02),
    10: (-3.4998, -1.5893e+00, 4.0076e+00, -7.9985e+00, 1.0974e+01, -8.9124e+00, 3.8645e+00, -6.9725e-01),
    11: (-4.0896, -6.3671e-01, 1.2313e+00, -1.9497e+00, 2.0349e+00, -1.3194e+00, 4.7646e-01, -7.2472e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780460B2/embodiment-7")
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
