"""US10379322B2/embodiment-9: miniature camera lens, 5 elements, 9.62 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.62 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.778, 0.924, (1.511, 56.8)),  # 1
    (9.985, 0.146, None),
    (INF, 0.181, None),  # 3: stop
    (-6.659, 0.25, (1.639, 23.5)),
    (3.992, 0.331, None),  # 5
    (3.427, 0.558, (1.671, 19.3)),
    (71.129, 0.04, None),
    (12.34, 0.622, (1.534, 55.9)),
    (-3.325, 0.04, None),
    (5.287, 0.617, (1.584, 28.2)),  # 10
    (1.651, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.15, None),
    (INF, 5.3, (1.517, 64.2)),
    (INF, 1.755, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.41992, 1.7883e-03, 3.2275e-03, -3.3798e-03, 1.129e-03, -1.9031e-04, 0.0, 0.0),
    2: (-66.96, 1.0375e-02, -1.916e-03, 1.8725e-03, -1.5558e-03, 2.2352e-04, 0.0, 0.0),
    4: (-97.941, -1.14e-01, 1.4065e-01, -8.2207e-02, 2.6645e-02, -4.6426e-03, 3.4401e-04, 0.0),
    5: (-8.7356, -1.2661e-01, 1.2766e-01, -5.4006e-02, 6.0192e-03, 2.9893e-03, -1.0962e-03, 1.1207e-04),
    6: (-3.0917, -4.8295e-02, -2.6813e-03, 2.4675e-02, -1.5641e-02, 4.2779e-03, -5.3367e-04, 2.4595e-05),
    7: (-91.489, 3.2171e-02, -1.1842e-01, 1.2579e-01, -6.8557e-02, 2.0586e-02, -3.2883e-03, 2.2128e-04),
    8: (25.456, 7.0691e-02, -1.52e-01, 1.407e-01, -6.7388e-02, 1.7244e-02, -2.3265e-03, 1.3609e-04),
    9: (-31.278, 7.8012e-03, -7.669e-02, 1.0357e-01, -6.3069e-02, 1.984e-02, -3.2056e-03, 2.1505e-04),
    10: (-86.88, 3.9136e-02, -1.7225e-01, 2.2453e-01, -1.5597e-01, 5.9252e-02, -1.1654e-02, 9.331e-04),
    11: (-9.2972, 8.5367e-02, -1.437e-01, 1.5155e-01, -1.0356e-01, 4.2273e-02, -9.2539e-03, 8.3277e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10379322B2/embodiment-9")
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
