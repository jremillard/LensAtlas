"""US12449638B2/table-9: miniature camera lens, 6 elements, 6.696 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.696 / 2.05
HALF_FIELD = 24.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.847, None),  # 1: stop
    (1.816, 1.204, (1.5444, 55.82)),
    (-3.352, 0.087, None),
    (-7.247, 0.208, (1.6701, 19.39)),
    (4.81, 0.197, None),  # 5
    (-24.487, 0.278, (1.5444, 55.82)),
    (4.897, 0.504, None),
    (14.44, 0.163, (1.5876, 29.04)),
    (6.287, 1.24, None),
    (-39.557, 1.025, (1.661, 20.53)),  # 10
    (-5.82, 0.076, None),
    (-4.085, 0.223, (1.5346, 55.69)),
    (55.893, 0.461, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.414, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.34377, 3.515e-03, 2.3512e-03, -3.0363e-03, 1.7039e-03, -4.6907e-04, -7.263e-05, 3.3102e-05),
    3: (-75.715, 6.6227e-02, -9.9797e-02, 1.0697e-01, -7.2086e-02, 2.882e-02, -6.1818e-03, 5.4874e-04),
    4: (-593.98, 1.8328e-01, -3.5905e-01, 5.877e-01, -5.5841e-01, 3.0569e-01, -8.7563e-02, 1.0057e-02),
    5: (13.281, 9.9351e-02, -2.9679e-01, 8.3235e-01, -1.0152e+00, 6.6183e-01, -2.1053e-01, 2.6974e-02),
    6: (-3300.0, 8.4955e-02, 7.178e-02, -1.4626e-02, -8.4972e-02, 1.3101e-01, -9.0856e-02, 2.9296e-02),
    7: (14.537, 9.8844e-02, 1.7268e-02, -1.6598e-01, 2.6645e-01, -3.3004e-01, 2.3558e-01, -7.7409e-02),
    8: (-44.842, -2.1255e-01, -7.8127e-03, 1.8965e-01, -6.2276e-01, 8.6849e-01, -6.1815e-01, 1.6171e-01),
    9: (-50.6, -1.6906e-01, 7.0073e-02, -1.1137e-01, 1.7436e-01, -1.6168e-01, 7.446e-02, -9.5779e-03),
    10: (396.97, -4.5945e-02, 8.4439e-02, -1.3976e-01, 1.0303e-01, -3.9919e-02, 7.7646e-03, -5.9064e-04),
    11: (-122.01, -1.0305e-01, 7.4054e-02, -4.3817e-02, 1.4673e-02, -2.6477e-03, 2.1593e-04, -4.3677e-06),
    12: (-77.208, -2.0794e-01, 1.6674e-01, -6.786e-02, 1.616e-02, -2.2725e-03, 1.7484e-04, -5.6558e-06),
    13: (371.32, -1.1144e-01, 8.5504e-02, -3.4373e-02, 8.0296e-03, -1.1091e-03, 8.3219e-05, -2.5867e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12449638B2/table-9")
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
