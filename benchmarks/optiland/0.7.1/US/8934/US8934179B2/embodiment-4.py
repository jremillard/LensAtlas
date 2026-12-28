"""US8934179B2/embodiment-4: miniature camera lens, 5 elements, 4 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4 / 2.2
HALF_FIELD = 35.536

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.225, None),  # 1: stop
    (1.714, 0.617, (1.535, 56.16)),
    (-7.181, 0.023, None),
    (7.867, 0.28, (1.635, 23.91)),
    (1.864, 0.377, None),  # 5
    (6.208, 0.436, (1.535, 56.16)),
    (7.014, 0.278, None),
    (6.053, 0.55, (1.535, 56.16)),
    (50.0, 0.263, None),
    (2.227, 0.84, (1.535, 56.16)),  # 10
    (1.456, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.66, 3.944e-02, -3.645e-02, 5.301e-02, -5.023e-02, 0.0, 0.0, 0.0),
    3: (0.0, 1.223e-01, -1.438e-01, 5.707e-03, 1.473e-02, 0.0, 0.0, 0.0),
    4: (0.0, 4.176e-02, 4.942e-02, -1.905e-01, 1.167e-01, 1.13e-03, 0.0, 0.0),
    5: (-0.3348, -9.291e-02, 2.739e-01, -3.065e-01, 1.623e-01, -1.734e-02, 0.0, 0.0),
    6: (0.0, -1.365e-01, 8.053e-02, 7.214e-03, -4.762e-02, 5.334e-02, -1.668e-02, 0.0),
    7: (-89.49, -1.148e-01, -3.033e-02, 1.765e-03, 2.057e-02, 0.0, 0.0, 0.0),
    8: (-21.28, 5.853e-02, -9.973e-02, -1.736e-02, 1.296e-02, 9.31e-04, -1.363e-03, 0.0),
    9: (0.0, -4.184e-02, 9.287e-02, -1.04e-01, 4.104e-02, -6.824e-03, 0.0, 0.0),
    10: (0.0, -3.015e-01, 9.151e-02, -4.778e-03, -4.021e-03, -6.595e-04, 0.0, 0.0),
    11: (-3.428, -1.315e-01, 5.033e-02, -1.433e-02, 2.562e-03, -2.475e-04, 4.77e-06, 6.12e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8934179B2/embodiment-4")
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
