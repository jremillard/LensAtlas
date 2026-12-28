"""US7755854B2/example-7: miniature camera lens, 4 elements, 5.7 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.7 / 2.88
HALF_FIELD = 31.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (1.848, 1.14, (1.48749, 70.2)),
    (-95.262, 0.07, None),
    (5.46, 0.4, (1.80518, 25.4)),
    (2.713, 0.92, None),  # 5
    (-4.199, 1.1, (1.58144, 40.7)),
    (-1.479, 0.32, None),
    (-7.764, 0.65, (1.65844, 50.9)),
    (2.299, 0.8, None),
    (INF, 0.1, (1.51633, 64.1)),  # 10
    (INF, 0.675212, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.57963, 9.623e-03, 1.9383e-03, -1.2265e-03, 0.0, 0.0),
    3: (30.0, -1.2157e-02, -2.2137e-02, 7.6278e-03, 0.0, 0.0),
    4: (1.6854, -1.919e-02, -2.8386e-02, 1.4211e-02, 0.0, 0.0),
    5: (3.3087, -1.4988e-02, -2.1312e-02, 8.5266e-03, 2.4378e-04, 0.0),
    6: (6.8376, 1.5303e-02, -2.1428e-02, 1.2302e-02, -3.4621e-03, 0.0),
    7: (-4.166, -3.7059e-02, 8.5494e-03, -2.7896e-03, 1.6277e-03, -2.6575e-04),
    8: (3.5029, -5.377e-02, 9.6295e-03, 9.4074e-04, -3.1205e-04, 1.8359e-05),
    9: (-15.717, -4.7803e-02, 9.9122e-03, -1.5566e-03, 1.337e-04, -4.618e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7755854B2/example-7")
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
