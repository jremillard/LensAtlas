"""US8934176B2/table-1: camera lens, 10 elements, 10.3 mm, f/3.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 10.3 / 3.31
HALF_FIELD = 38.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.6779, 1.3, (1.85135, 40.1)),  # 1
    (7.8525, 7.25, None),
    (-94.6821, 1.0, (1.83481, 42.72)),
    (34.1506, 0.31, None),
    (18.6651, 2.51, (1.86074, 23.06)),  # 5
    (78.9142, 23.502, None),
    (18.1125, 1.3, (1.83441, 37.28)),
    (12.2772, 1.76, (1.59319, 67.87)),
    (-2494.0282, 3.9922, None),
    (INF, 1.0, None),  # 10: stop
    (23.3375, 1.67, (1.744, 44.78)),
    (-19.5626, 1.0, (1.6727, 32.11)),
    (-219.6865, 2.59, None),
    (106.9379, 1.53, (1.80486, 24.73)),
    (28.0039, 1.36, None),  # 15
    (352.0524, 0.83, (1.79952, 42.24)),
    (10.0128, 2.17, (1.6935, 53.2)),
    (-38.1016, 18.729319, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.354, 1.2719e-05, 5.3251e-07, -4.7392e-09, 4.5963e-11),
    7: (-2.0893, 3.0467e-05, 9.8555e-08, -1.0556e-08, 2.2926e-10),
    18: (0.0, 6.6102e-05, 5.9125e-08, 3.8159e-08, -1.1681e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8934176B2/table-1")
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
