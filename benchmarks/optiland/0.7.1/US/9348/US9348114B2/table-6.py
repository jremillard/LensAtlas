"""US9348114B2/table-6: miniature camera lens, 6 elements, 5.463 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.463 / 1.8
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.58892, None),  # 1: stop
    (2.26766, 0.818208, (1.565, 58)),
    (-85.0512, 0.087337, None),
    (14.82345, 0.23, (1.64, 23.3)),
    (3.14373, 0.246923, None),  # 5
    (2.0274, 0.23, (1.565, 54.5)),
    (1.85103, 0.70132, None),
    (208.9131, 0.680346, (1.565, 58)),
    (-10.6126, 0.732252, None),
    (-4.72227, 0.490607, (1.565, 58)),  # 10
    (-1.71519, 0.726112, None),
    (-10.3079, 0.323007, (1.514, 56.8)),
    (2.33048, 0.8, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.238629, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.300644, 3.56068e-03, 7.67102e-04, 4.521e-04, -8.31394e-05, 0.0, 0.0),
    3: (49.997878, 1.04317e-03, 2.76805e-03, -9.69809e-04, 1.10005e-04, 0.0, 0.0),
    4: (32.65165, 1.05978e-02, -6.32333e-03, 3.05757e-03, -3.91978e-04, 0.0, 0.0),
    5: (2.787043, 1.68596e-04, -3.41451e-03, 2.05645e-04, 8.82981e-04, 0.0, 0.0),
    6: (-3.417177, -2.64794e-02, 9.24192e-03, -8.23119e-03, 2.54254e-03, 0.0, 0.0),
    7: (-4.24191, 5.53933e-03, -7.07464e-03, 6.37612e-04, 6.28261e-04, 0.0, 0.0),
    8: (50.0, -2.70309e-02, 1.44237e-03, -1.00882e-03, 1.91229e-04, 0.0, 0.0),
    9: (5.918179, -2.98285e-02, -2.09274e-04, -8.9813e-04, 2.6112e-05, 0.0, 0.0),
    10: (3.269456, -2.68354e-02, -6.11456e-04, 6.57434e-04, -2.8441e-04, 8.14776e-06, 1.18153e-05),
    11: (-3.252797, -2.70458e-02, 2.0107e-03, 1.73164e-04, 4.89943e-05, 7.98782e-06, -2.42034e-06),
    12: (7.130421, -2.07298e-03, 3.39344e-04, 6.22644e-05, -4.42564e-06, -4.16149e-07, 3.1614e-08),
    13: (-9.299637, -1.19688e-02, 9.97903e-04, -1.07959e-04, 2.76221e-06, 2.61567e-07, -1.88465e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348114B2/table-6")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
