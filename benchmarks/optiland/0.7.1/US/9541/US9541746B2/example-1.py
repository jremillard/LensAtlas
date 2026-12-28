"""US9541746B2/example-1: camera lens, 10 elements, 49.1 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 49.1 / 1.45
HALF_FIELD = 23.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (-310.269, 4.18, (1.854, 40.4)),  # 1
    (-54.71, 2.83, None),
    (-51.86, 1.3, (1.85478, 24.8)),
    (-265.838, 1.42, None),
    (57.252, 6.42, (1.7725, 49.6)),  # 5
    (-68.478, 0.51, None),
    (-511.783, 1.1, (1.60311, 60.6)),
    (23.785, 1.99, (1.80809, 22.8)),
    (28.769, 11.24, None),
    (INF, 0.7, None),  # 10: stop
    (71.034, 5.4, (1.883, 40.8)),
    (-33.098, 1.2, (1.60342, 38)),
    (29.672, 7.62, None),
    (-17.914, 1.5, (1.85478, 24.8)),
    (69.881, 6.87, (1.883, 40.8)),  # 15
    (-32.303, 0.15, None),
    (144.375, 7.62, (1.854, 40.4)),
    (-35.185, 38.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.1582e-06, -2.66397e-09, 1.63206e-12, -3.42288e-17),
    6: (0.0, -3.12237e-07, 5.76283e-09, -8.37899e-12, 4.69602e-15),
    18: (0.0, 3.65767e-06, 1.15138e-09, 2.4105e-12, -1.89551e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541746B2/example-1")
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
