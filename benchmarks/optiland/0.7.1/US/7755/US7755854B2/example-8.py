"""US7755854B2/example-8: miniature camera lens, 4 elements, 4.74 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.74 / 2.88
HALF_FIELD = 31.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (3.655, 1.02, (1.5318, 56)),
    (-2.318, 0.1, None),
    (7.13, 0.45, (1.607, 27)),
    (1.745, 0.65, None),  # 5
    (-5.225, 1.5, (1.5318, 56)),
    (-1.144, 0.24, None),
    (-8.592, 0.69, (1.5318, 56)),
    (1.455, 0.6, None),
    (INF, 0.1, (1.51633, 64.1)),  # 10
    (INF, 0.806147, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.7809, -2.7005e-02, -1.2129e-02, -1.6004e-02, 0.0, 0.0),
    3: (1.6351, 1.5981e-03, -3.4671e-03, -4.0671e-04, 0.0, 0.0),
    4: (-30.0, -6.2749e-02, 2.9073e-02, -1.4882e-03, 0.0, 0.0),
    5: (-1.9588, -4.4038e-02, 3.802e-02, -8.3151e-03, 1.0437e-03, 0.0),
    6: (5.7114, 1.4714e-02, 6.8517e-04, 9.5787e-03, -1.7064e-03, 0.0),
    7: (-3.3363, -4.9688e-02, 2.1608e-02, -4.9641e-03, 1.7453e-03, -1.6412e-04),
    8: (15.872, -4.6469e-02, 1.6093e-02, -7.5504e-04, -5.5724e-04, 9.7186e-05),
    9: (-8.2473, -5.0312e-02, 1.3549e-02, -2.5345e-03, 2.453e-04, -1.0564e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7755854B2/example-8")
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
