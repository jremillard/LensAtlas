"""US8670194B2/embodiment-3: camera lens, 7 elements, 14.55 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14.55 / 2.58
HALF_FIELD = 37.1364

ROWS = [  # radius, thickness, (index, Abbe number)
    (-303.9249, 0.7, (1.58332, 59.1)),  # 1
    (12.886, 2.3494, None),
    (21.6731, 1.4707, (1.90366, 31.3)),
    (-106.2927, 1.3518, None),
    (INF, 3.4635, None),  # 5: stop
    (INF, 1.7437, None),
    (-5.5674, 0.5, (1.75211, 25)),
    (-48.0086, 0.01, (1.56732, 42.8)),
    (-48.0086, 2.8178, (1.8042, 46.5)),
    (-8.6014, 0.2, None),  # 10
    (35.4273, 4.3, (1.66547, 55.2)),
    (-10.8174, 1.6, None),
    (244.8346, 0.8, (1.684, 31.3)),
    (30.3014, 15.872619, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.18e-05, -6.56e-06, 2.59e-07, -5.38e-09, 4.54e-11),
    2: (0.0, 3.56e-05, -1.33e-05, 6.63e-07, -1.85e-08, 2.11e-10),
    11: (0.0, -2.67e-05, -5.47e-07, 1.31e-08, -7.08e-11, 0.0),
    12: (0.0, 2.16e-04, -3.18e-06, 7.85e-08, -8.44e-10, 4.55e-12),
    14: (0.0, -7.15e-05, 3.59e-06, -7.29e-08, 7.96e-10, -3.52e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670194B2/embodiment-3")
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
