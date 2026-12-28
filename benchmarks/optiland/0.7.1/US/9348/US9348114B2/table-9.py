"""US9348114B2/table-9: miniature camera lens, 6 elements, 5.453 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.453 / 1.8
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.58787, None),  # 1: stop
    (2.26771, 0.803238, (1.565, 58)),
    (81.26705, 0.147756, None),
    (98.33921, 0.23, (1.64, 23.3)),
    (3.96217, 0.238779, None),  # 5
    (2.0534, 0.23, (1.565, 58)),
    (1.92926, 0.893672, None),
    (6.4596, 0.569352, (1.573, 49.7)),
    (10.9472, 0.676192, None),
    (-14.5854, 0.687274, (1.565, 58)),  # 10
    (-1.6694, 0.597669, None),
    (-4.94874, 0.23, (1.556, 56.5)),
    (2.2021, 0.8, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.450521, 5.67247e-03, 5.78422e-04, 4.67738e-04, -5.00953e-05, 0.0, 0.0),
    3: (-48.725365, -1.13247e-03, 1.83538e-03, -2.92108e-04, -1.02588e-05, 0.0, 0.0),
    4: (49.761318, 2.41397e-02, -7.05648e-03, 2.02366e-03, -1.89609e-04, 0.0, 0.0),
    5: (5.002971, 8.94641e-03, 5.97922e-03, -4.95587e-03, 1.7443e-03, 0.0, 0.0),
    6: (-6.351272, -5.64763e-03, -6.34865e-03, -4.44705e-04, 1.1276e-03, 0.0, 0.0),
    7: (-4.129536, -1.16224e-02, 9.34168e-04, -1.54792e-03, 8.98805e-04, 0.0, 0.0),
    8: (-22.965676, -9.13135e-03, 4.23115e-04, 1.71396e-04, -5.56859e-05, 0.0, 0.0),
    9: (-42.090107, -1.75262e-02, -1.60304e-04, 4.58855e-05, 4.24351e-06, 0.0, 0.0),
    10: (26.470813, -1.42395e-02, 1.55908e-04, -2.77803e-04, 1.71584e-05, 4.37066e-06, 6.01448e-08),
    11: (-4.117222, -1.19845e-02, 1.958e-03, 1.77573e-05, -5.45936e-06, -8.4924e-07, -1.90929e-08),
    12: (-22.741768, -2.0441e-03, -2.84462e-05, 4.59809e-05, -2.53949e-06, -3.88178e-09, 2.0686e-09),
    13: (-12.238399, -8.90659e-03, 7.95321e-04, -9.11028e-05, 1.11817e-06, 1.90218e-07, -4.0944e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348114B2/table-9")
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
