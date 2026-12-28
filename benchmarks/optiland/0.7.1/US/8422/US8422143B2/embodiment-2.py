"""US8422143B2/embodiment-2: wide-angle lens, 14 elements, 25.71 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 25.71 / 4.1
HALF_FIELD = 54.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.874, 3.0, (1.83481, 42.7)),  # 1
    (26.785, 14.69, None),
    (48.991, 4.0, (1.8061, 40.7)),
    (26.493, 14.47, None),
    (-71.737, 2.5, (1.618, 63.4)),  # 5
    (71.737, 2.34, None),
    (184.266, 9.33, (1.6727, 32.2)),
    (-30.158, 2.5, (1.84666, 23.8)),
    (149.776, 1.66, None),
    (61.757, 0.2, (1.52972, 42.7)),  # 10
    (75.302, 10.16, (1.58267, 46.6)),
    (-34.896, 13.05, None),
    (INF, 3.0, (1.51633, 64.1)),
    (INF, 5.0, None),
    (47.152, 3.89, (1.84666, 23.8)),  # 15
    (-94.756, 1.5, (1.51742, 52.2)),
    (38.948, 5.0, None),
    (INF, 12.79, None),  # 18: stop
    (28.083, 4.4, (1.4586, 90.2)),
    (-64.295, 1.5, (1.834, 37.3)),  # 20
    (25.283, 8.12, (1.48749, 70.4)),
    (-40.321, 0.95, None),
    (-86.642, 1.5, (1.90366, 31.3)),
    (39.9, 7.73, (1.58913, 61.2)),
    (-32.524, 60.490762, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 8.062e-06, -2.103e-09, 7.168e-12),
    10: (0.0, -9.285e-06, 9.335e-09, -4.413e-12),
    25: (0.0, 4.918e-06, 2.318e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8422143B2/embodiment-2")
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
