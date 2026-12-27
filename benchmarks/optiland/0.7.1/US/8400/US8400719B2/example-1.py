"""US8400719B2/example-1: camera lens, 9 elements, 17.487 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 17.487 / 1.75
HALF_FIELD = 32.3373

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.6162, 2.8362, (1.89292, 35.6)),  # 1
    (49.6952, 0.2, None),
    (31.0175, 1.0, (1.51788, 70.1)),
    (11.9874, 11.1817, None),
    (INF, 4.07, None),  # 5: stop
    (-9.3974, 0.7, (1.7425, 27.2)),
    (26.3466, 0.01, (1.56732, 42.8)),
    (26.3466, 3.9978, (1.883, 40.8)),
    (-14.5614, 0.2, None),
    (18.4459, 5.1648, (1.883, 40.8)),  # 10
    (-23.9699, 0.01, (1.56732, 42.8)),
    (-23.9699, 0.7, (1.64642, 33)),
    (15.6995, 1.1904, None),
    (25.1946, 2.513, (1.68863, 52.9)),
    (-63.4953, 16.22238, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 7.34318e-06, 5.8704e-08, 0.0),
    15: (-1.0, 8.97198e-05, 1.9408e-08, 4.82039e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-1")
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
