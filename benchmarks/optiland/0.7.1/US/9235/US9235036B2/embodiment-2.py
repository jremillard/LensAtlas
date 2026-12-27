"""US9235036B2/embodiment-2: zoom lens, 13 elements, 9.255 to 66.298 mm, f/2.92 to 2.89. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d22
    1: (9.255, 2.921, 1.85, 24.084, 2.978, 6.786),
    2: (24.802, 2.924, 19.096, 9.885, 7.172, 16.187),
    3: (66.298, 2.894, 40.838, 4.784, 7.416, 25.835),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.75812e-05, 2.91614e-07, -1.41906e-09, 2.03175e-12),
    7: (0.0, -5.14648e-05, 1.9985e-08, 8.37245e-10, 3.01957e-11),
    11: (0.0, 1.90001e-05, 1.74336e-07, -1.90465e-09, 0.0),
    12: (0.0, -1.9588e-05, 1.72613e-09, -2.23415e-09, 0.0),
    14: (0.0, -3.62335e-05, 1.03012e-07, -3.50669e-09, 2.45123e-11),
    15: (0.0, 1.38299e-05, 1.1293e-07, -3.96021e-09, 3.06444e-11),
    19: (0.0, -3.80443e-05, 8.52088e-08, -4.24643e-09, 1.41913e-11),
    20: (0.0, 1.22701e-05, 1.6901e-07, -4.50441e-09, 1.17494e-11),
    21: (0.0, 6.44216e-05, -2.11076e-07, -3.53459e-09, 2.28899e-11),
    22: (0.0, 6.47971e-05, -3.96005e-07, 7.88268e-10, -1.33499e-11),
    23: (0.0, 4.21143e-05, -9.96603e-09, 3.65241e-10, 4.4763e-12),
    24: (0.0, 1.3079e-04, -5.52051e-07, 3.40903e-09, -2.62197e-12),
}  # fmt: skip


def rows(d5, d12, d20, d22):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (63.11, 1.3, (1.847, 23.784)),  # 1
        (46.279, 6.38, (1.497, 81.607)),
        (394.957, 0.2, None),
        (51.087, 4.52, (1.593, 67.001)),
        (162.561, d5, None),  # 5
        (61.741, 0.8, (1.801, 45.449)),
        (9.67, 6.11, None),
        (-26.161, 0.8, (1.729, 54.673)),
        (76.564, 2.636, (1.946, 17.984)),
        (-22.704, 1.022, None),  # 10
        (-14.907, 0.9, (1.821, 24.058)),
        (-40.507, d12, None),
        (INF, 1.0, None),  # 13: stop
        (16.903, 6.2, (1.592, 67.022)),
        (-31.363, 2.761, None),  # 15
        (58.327, 3.393, (1.593, 67.001)),
        (-18.745, 1.0, (1.75, 35.04)),
        (17.238, 3.127, None),
        (18.762, 5.018, (1.619, 63.854)),
        (-26.287, d20, None),  # 20
        (-64.658, 0.95, (1.697, 55.46)),
        (25.79, d22, None),
        (23.151, 6.7, (1.619, 63.854)),
        (-55.643, 4.403, None),
        (INF, 0.3, (1.5168, 64.1664)),  # 25
        (INF, 1.95, None),
        (INF, 0.5, (1.5168, 64.1664)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9235036B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
