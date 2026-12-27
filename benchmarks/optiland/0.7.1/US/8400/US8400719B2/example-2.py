"""US8400719B2/example-2: camera lens, 9 elements, 16.987 mm, f/1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 16.987 / 1.77
HALF_FIELD = 32.9941

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.4087, 2.9845, (1.894, 35.1)),  # 1
    (68.8463, 0.2, None),
    (39.2891, 1.0, (1.51788, 70.1)),
    (11.6521, 11.182, None),
    (INF, 4.07, None),  # 5: stop
    (-9.3839, 0.7, (1.75018, 26.9)),
    (27.947, 0.01, (1.56732, 42.8)),
    (27.947, 3.5055, (1.883, 40.8)),
    (-14.1399, 0.2, None),
    (18.8335, 5.4962, (1.883, 40.8)),  # 10
    (-22.7906, 0.01, (1.56732, 42.8)),
    (-22.7906, 0.7, (1.63911, 33.6)),
    (15.9169, 1.1303, None),
    (24.7666, 2.586, (1.68863, 52.9)),
    (-56.9936, 16.221325, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -4.57047e-06, 1.32032e-09, 0.0),
    15: (-1.0, 9.04831e-05, 3.96224e-08, 4.6774e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-2")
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
