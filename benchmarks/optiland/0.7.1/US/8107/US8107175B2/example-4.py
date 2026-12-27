"""US8107175B2/example-4: camera lens, 5 elements, 18.707 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 18.707 / 2.85
HALF_FIELD = 38.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.9517, 1.6, (1.58313, 59.46)),  # 1
    (9.0218, 14.5343, None),
    (16.5069, 3.2, (1.804, 46.58)),
    (-192.1907, 3.8579, None),
    (INF, 2.8, None),  # 5: stop
    (-35.8357, 1.0, (1.6727, 32.11)),
    (10.0697, 4.2, (1.59201, 67.02)),
    (-20.3713, 6.84247, None),
    (140.0, 1.93, (1.72916, 54.66)),
    (-145.2578, 18.083688, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.3706, 1.853e-04, 2.6838e-07, 2.0216e-09, 2.7654e-11),
    8: (0.0, 9.7867e-05, 5.2288e-07, -1.0625e-08, 4.2263e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8107175B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
