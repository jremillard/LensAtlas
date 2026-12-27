"""US11314066B2/example-9: camera lens, 17 elements, 24.8 mm, f/3.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 24.8 / 3.69
HALF_FIELD = 42.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (3442.9453, 2.0, (2.001, 29.12)),  # 1
    (67.9723, 9.758, (1.59319, 67.9)),
    (-152.3923, 0.2, None),
    (58.4962, 5.618, (1.816, 46.59)),
    (401.1678, 2.0, None),  # 5
    (-290.9507, 1.4, (1.883, 40.66)),
    (23.95, 5.968, None),
    (-85.0139, 1.2, (1.83481, 42.73)),
    (-120.7468, 5.617, (1.84666, 23.8)),
    (-22.1853, 1.2, (1.816, 46.59)),  # 10
    (-285.7763, 40.184, None),
    (INF, 0.2, None),  # 12: stop
    (43.7782, 3.108, (1.6968, 55.52)),
    (471.1855, 0.2, None),
    (32.7556, 1.0, (1.83481, 42.73)),  # 15
    (21.7787, 4.328, (1.59319, 67.9)),
    (90.7958, 0.2, None),
    (34.8267, 4.022, (1.58144, 40.98)),
    (-155.1147, 2.003, None),
    (-30.217, 1.817, (1.902, 25.26)),  # 20
    (-25.8045, 0.2, None),
    (-168.2619, 1.0, (1.90366, 31.27)),
    (32.2596, 10.844, None),
    (38.3747, 4.859, (1.497, 81.73)),
    (-32.437, 1.0, (2.00069, 25.46)),  # 25
    (-70.7616, 15.034, None),
    (-63.4136, 3.063, (1.56732, 42.58)),
    (-25.4716, 9.603, None),
    (-40.3736, 1.5, (1.816, 46.59)),
    (223.1585, 13.254055, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.1299e-06, -1.48448e-09, 2.59485e-12, -2.03608e-15),
    20: (0.0, -1.25538e-05, 2.12431e-08, -1.3533e-10, 4.53472e-13),
    28: (0.0, 2.57266e-05, 5.03605e-08, -2.10329e-10, 3.9869e-13),
    29: (0.0, 1.2311e-05, 2.00664e-08, -1.99371e-10, 2.96093e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314066B2/example-9")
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
