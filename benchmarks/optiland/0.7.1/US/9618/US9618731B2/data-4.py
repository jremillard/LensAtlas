"""US9618731B2/data-4: wide-angle lens, 6 elements, 2.48 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.48 / 2.88
HALF_FIELD = 51.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.48, 0.6, (1.6968, 55.5)),  # 1
    (3.579, 1.34, None),
    (7.703, 0.5, (1.6935, 53.2)),
    (2.284, 1.4, None),
    (12.052, 1.72, (1.70154, 41.2)),  # 5
    (-12.052, 0.06, None),
    (INF, 2.31, None),  # 7: stop
    (9.461, 2.27, (1.59201, 67)),
    (-3.394, 0.1, None),
    (8.922, 2.2, (1.48749, 70.2)),  # 10
    (-6.104, 0.45, (1.95906, 17.5)),
    (126.862, 3.78, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.89811e-03, -3.19022e-04, 0.0, 0.0),
    4: (0.0, -4.6959e-04, 9.20615e-04, -2.31641e-04, -6.94765e-05),
    8: (0.0, -2.84486e-03, 1.65312e-04, 0.0, 0.0),
    9: (0.0, 3.59159e-03, -9.10774e-06, 3.06456e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9618731B2/data-4")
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
