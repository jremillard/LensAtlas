"""US11106012B2/embodiment-7: wide-angle lens, 6 elements, 1.85 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.85 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.698, 0.775, (1.6, 60)),  # 1
    (-44.022, 0.439, None),
    (-100.0, 0.571, (1.669, 19.5)),
    (24.132, 0.144, None),
    (INF, -0.011, None),  # 5: stop
    (4.79, 0.636, (1.6, 60)),
    (-1.231, -0.043, None),
    (INF, 0.276, None),
    (4.028, 0.25, (1.66, 20.4)),
    (2.106, 0.564, None),  # 10
    (-1.94, 0.752, (1.6, 60)),
    (-0.773, 0.03, None),
    (1.421, 0.34, (1.639, 23.5)),
    (0.596, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.629, 1.6473e-01, -8.6875e-02, 4.4336e-02, -1.5723e-02, 3.6212e-03, -4.7731e-04, 2.7179e-05),
    2: (48.665, 2.5351e-01, 3.4491e-02, -4.5107e-01, 1.0843e+00, -1.1989e+00, 6.9357e-01, -1.5482e-01),
    3: (90.0, 4.0088e-02, -2.3534e-01, 7.1432e-01, -1.5556e+00, 2.007e+00, -1.434e+00, 4.3769e-01),
    4: (-89.537, 9.5065e-02, -1.3905e-01, 2.5282e+00, -1.6342e+01, 6.2759e+01, -1.244e+02, 1.0855e+02),
    6: (36.71, -5.5707e-02, 3.1603e-01, -6.6878e+00, 4.7447e+01, -2.0063e+02, 4.5891e+02, -4.5267e+02),
    7: (0.41924, -3.3359e-02, -2.9794e-01, 2.3468e+00, -1.0996e+01, 2.5692e+01, -3.0604e+01, 1.3269e+01),
    9: (7.308, -2.8354e-01, 8.2805e-02, -4.6045e-01, 1.7528e+00, -4.1319e+00, 4.5526e+00, -2.0441e+00),
    10: (-0.45111, -1.5688e-01, -5.7491e-02, 3.2648e-01, -5.0409e-01, 4.0319e-01, -1.6642e-01, 2.7277e-02),
    11: (0.70597, 1.9715e-01, -2.4555e-01, 2.5134e-01, -1.2988e-01, 4.6331e-02, -1.3298e-02, 2.2624e-03),
    12: (-1.4768, 3.4259e-01, -5.7747e-01, 5.2437e-01, -2.6835e-01, 8.3898e-02, -1.5164e-02, 1.2037e-03),
    13: (-31.079, -1.0191e-01, -1.9951e-01, 2.1412e-01, -9.8697e-02, 2.5144e-02, -3.3977e-03, 1.8886e-04),
    14: (-5.3774, -1.5305e-01, 6.9137e-02, -2.0809e-02, 2.6796e-03, 1.7446e-04, -9.5615e-05, 8.0589e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106012B2/embodiment-7")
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
