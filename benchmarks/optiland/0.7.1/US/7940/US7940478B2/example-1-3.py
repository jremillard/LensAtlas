"""US7940478B2/example-1-3: camera lens, 5 elements, 14.26 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 14.26 / 2.91
HALF_FIELD = 31.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.6464, 0.9, (1.6691, 55.42)),  # 1
    (5.7001, 0.75, None),
    (7.7231, 1.67, (1.883, 40.76)),
    (24.6238, 0.2, None),
    (INF, 1.4, None),  # 5
    (INF, 2.4197, None),  # 6: stop
    (INF, 1.5, None),
    (-5.0699, 0.9, (1.8081, 22.76)),
    (-18.595, 3.0, (1.804, 46.57)),
    (-7.0355, 0.2, None),  # 10
    (26.758, 3.12, (1.61881, 63.85)),
    (-18.8179, 9.9683, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.5, None),
    (INF, 1.87, (1.51633, 64.14)),  # 15
    (INF, 0.4, None),
    (INF, 0.7, (1.51633, 64.14)),
    (INF, 0.511553, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.7002, -7.4793e-04, -3.1424e-05, 2.0843e-07, -1.301e-07),
    12: (-8.0961, -3.0038e-05, 1.0404e-06, -1.2568e-09, -4.703e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7940478B2/example-1-3")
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
