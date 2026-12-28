"""US10120172B2/data-1: camera lens, 10 elements, 36.1 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 36.1 / 2.92
HALF_FIELD = 20.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.165, 2.48, (1.85478, 24.8)),  # 1
    (3300.513, 1.0, (1.48749, 70.2)),
    (10.582, 5.9, None),
    (INF, 2.59, None),
    (-125.841, 2.25, (1.804, 46.6)),  # 5
    (-37.952, 4.58, None),
    (-15.269, 0.9, (1.85478, 24.8)),
    (59.19, 4.63, (1.7859, 44.2)),
    (-19.645, 0.18, None),
    (40.662, 5.98, (1.58313, 59.4)),  # 10
    (-17.849, 0.5, None),
    (INF, 3.08, None),  # 12: stop
    (-98.208, 2.15, (1.95906, 17.5)),
    (-23.966, 0.5, (1.8061, 33.3)),
    (21.148, 5.43, None),  # 15
    (INF, 12.37, None),
    (99.857, 7.67, (1.62299, 58.2)),
    (-19.603, 1.1, (1.6727, 32.1)),
    (-33.023, 35.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -9.11209e-06, -7.29675e-08, 6.7726e-10),
    11: (0.0, 2.71641e-05, -5.37377e-08, 7.10081e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10120172B2/data-1")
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
