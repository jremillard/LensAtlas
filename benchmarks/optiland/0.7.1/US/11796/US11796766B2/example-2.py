"""US11796766B2/example-2: miniature camera lens, 7 elements, 4.88 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.88 / 1.7
HALF_FIELD = 39.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.415, None),  # 1: stop
    (2.3033, 0.707, (1.5445, 55.98)),
    (5.3516, 0.1782, None),
    (3.3985, 0.2721, (1.6709, 19.48)),
    (2.7326, 0.3239, None),  # 5
    (5.8363, 0.6605, (1.5445, 55.98)),
    (-11.252, 0.3962, None),
    (-1.5256, 0.4, (1.6612, 20.37)),
    (-2.2715, 0.055, None),
    (1.9695, 0.4933, (1.5445, 55.98)),  # 10
    (2.5938, 0.5193, None),
    (10.3411, 0.48, (1.5348, 55.66)),
    (-16.0, 0.05, None),
    (3.4484, 0.5009, (1.5348, 55.66)),
    (1.5973, 0.2488, None),  # 15
    (INF, 0.21, (1.563, 51.3)),
    (INF, 0.7766, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -5.51218e-03, 9.3336e-03, -1.39167e-02, 8.20096e-03, -2.50334e-03, 7.96034e-05, 0.0, 0.0, 0.0),
    3: (0.0, -4.43784e-02, 1.23807e-03, 1.26112e-02, -1.49777e-02, 6.12738e-03, -9.63092e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.10653e-01, 2.00705e-03, 4.54758e-02, -3.6373e-02, 1.41495e-02, -2.06053e-03, 0.0, 0.0, 0.0),
    5: (0.199356, -9.75291e-02, 7.19159e-03, 1.64384e-02, -4.93712e-03, -1.88708e-03, 1.22912e-03, 0.0, 0.0, 0.0),
    6: (0.0, -1.78967e-02, -2.04806e-02, -1.00465e-03, 4.1696e-03, -6.60084e-03, 2.54724e-03, 0.0, 0.0, 0.0),
    7: (0.0, -3.65479e-03, -3.43083e-02, 2.91821e-02, -2.57634e-02, 1.02836e-02, -1.37476e-03, 0.0, 0.0, 0.0),
    8: (-0.966096, 1.00253e-01, -1.42612e-01, 1.38664e-01, -7.33209e-02, 2.12861e-02, -2.86457e-03, 8.22034e-05, 0.0, 0.0),
    9: (0.0, -1.22736e-02, 9.6154e-03, 5.23184e-03, 1.79563e-04, -2.49854e-04, -3.18128e-04, 9.66892e-05, 0.0, 0.0),
    10: (-3.55046, -1.01118e-01, 1.0408e-01, -1.02955e-01, 7.42956e-02, -3.89882e-02, 1.39668e-02, -3.17444e-03, 4.04071e-04, -2.15562e-05),
    11: (0.0, -5.55963e-02, 2.02861e-02, -1.53156e-02, 6.7581e-03, -1.90908e-03, 3.48198e-04, -4.15639e-05, 3.10546e-06, -1.1316e-07),
    12: (0.0, 9.77159e-03, -1.80178e-02, 3.15284e-03, -2.38894e-04, 1.13969e-05, -1.2742e-07, 3.36806e-09, -1.5437e-11, -2.63746e-10),
    13: (0.0, 1.46787e-01, -1.08337e-01, 4.70621e-02, -1.4702e-02, 3.26214e-03, -4.96823e-04, 4.86769e-05, -2.72204e-06, 6.53524e-08),
    14: (0.0, -6.30931e-02, 1.09607e-02, -1.86861e-03, 2.35922e-04, -1.85905e-05, 8.09661e-07, -1.22753e-08, 1.76872e-10, -4.00302e-11),
    15: (-6.47731, -5.85692e-02, 2.23407e-02, -8.19644e-03, 2.13178e-03, -3.76188e-04, 4.5009e-05, -3.48251e-06, 1.5503e-07, -2.97539e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11796766B2/example-2")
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
