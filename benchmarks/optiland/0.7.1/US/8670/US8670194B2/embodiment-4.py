"""US8670194B2/embodiment-4: camera lens, 7 elements, 14.45 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14.45 / 2.58
HALF_FIELD = 37.2974

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.9099, 0.7, (1.60602, 57.4)),  # 1
    (8.2316, 3.2432, None),
    (12.6391, 2.0108, (1.8045, 39.6)),
    (112.869, 2.0198, None),
    (INF, 3.6808, None),  # 5: stop
    (INF, 1.6984, None),
    (-5.7604, 0.45, (1.74077, 27.8)),
    (-87.7837, 0.01, (1.56732, 42.8)),
    (-87.7837, 2.6512, (1.8042, 46.5)),
    (-8.1685, 0.2, None),  # 10
    (24.5054, 4.4, (1.60602, 57.4)),
    (-11.0642, 1.8894, None),
    (-19.9882, 0.7, (1.684, 31.3)),
    (-105.1177, 15.045313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.85e-04, 4.42e-06, -5.27e-08, 2.86e-10),
    2: (0.0, -2.87e-04, -3.56e-07, 6.41e-08, -1.14e-09),
    11: (0.0, -6.37e-05, 3.64e-07, -2.81e-09, 3.77e-11),
    12: (0.0, 1.47e-04, 8.71e-07, -1.25e-08, 1.53e-10),
    13: (2.83, 5.75e-05, 7.16e-07, -7.82e-09, 8.78e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670194B2/embodiment-4")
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
