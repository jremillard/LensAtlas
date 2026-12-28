"""US8422143B2/embodiment-3: wide-angle lens, 13 elements, 26.75 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 26.75 / 4.1
HALF_FIELD = 47.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.954, 2.5, (1.7725, 49.6)),  # 1
    (21.336, 6.76, None),
    (35.596, 2.5, (1.8042, 46.5)),
    (27.789, 0.2, (1.52972, 42.7)),
    (25.145, 5.34, None),  # 5
    (85.493, 2.0, (1.7725, 49.6)),
    (27.446, 5.87, None),
    (-252.845, 4.89, (1.60342, 38)),
    (-54.581, 1.5, (1.58913, 61.2)),
    (-200.39, 3.0, None),  # 10
    (-78.777, 5.0, (1.58913, 61.2)),
    (-35.5, 8.0, None),
    (INF, 4.0, (1.744, 44.9)),
    (INF, 10.0, None),
    (38.468, 3.0, (1.62004, 36.3)),  # 15
    (360.226, 5.0, None),
    (INF, 12.87, None),  # 17: stop
    (134.338, 10.0, (1.4586, 90.2)),
    (-22.362, 1.5, (1.8042, 46.5)),
    (-324.793, 1.35, None),  # 20
    (37.789, 6.25, (1.4586, 90.2)),
    (-37.117, 1.11, None),
    (-80.507, 1.5, (1.8042, 46.5)),
    (21.927, 9.19, (1.58913, 61.2)),
    (-37.401, 62.106113, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.564e-06, -6.393e-09, 1.878e-11),
    11: (0.0, 4.258e-06, 1.265e-08, 2.096e-11),
    25: (0.0, 6.469e-06, 3.383e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8422143B2/embodiment-3")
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
