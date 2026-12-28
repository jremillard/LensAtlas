"""US8970966B2/example-2: camera lens, 6 elements, 39 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 39 / 2.8
HALF_FIELD = 29.02

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    10: (0.0, -3.4255e-05, 4.6012e-08, -2.0635e-09, 1.3485e-11),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.185, 3.07, (1.83481, 42.7)),  # 1
    (-93.918, 1.2, (1.53172, 48.8)),
    (13.191, 2.2, None),
    (15.211, 2.01, (1.6968, 55.5)),
    (28.38, 2.33, None),  # 5
    (INF, 5.12, None),  # 6: stop
    (-11.637, 1.0, (1.69895, 30.1)),
    (132.356, 3.35, (1.83481, 42.7)),
    (-18.087, 0.15, None),
    (-39.511, 3.08, (1.58313, 59.4)),  # 10
    (-15.371, 39.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle):
    lens = Optic("US8970966B2/example-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
