"""US8503096B2/example-1: camera lens, 7 elements, 25.669 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 25.669 / 1.44
HALF_FIELD = 22.9335

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.7454, 4.2023, (1.883, 40.8)),  # 1
    (68.346, 0.5883, None),
    (39.4209, 1.2, (1.51198, 54.6)),
    (10.0271, 5.9782, None),
    (INF, 5.64, None),  # 5: stop
    (-11.0338, 1.0, (1.80518, 25.5)),
    (34.6783, 6.5496, (1.883, 40.8)),
    (-17.8413, 0.1, None),
    (37.3883, 4.2055, (1.80139, 45.4)),
    (-32.9163, 1.91, None),  # 10
    (-126.8308, 1.0, (1.68893, 31.2)),
    (27.174, 6.2273, None),
    (114.1915, 3.9262, (1.8348, 42.7)),
    (-33.7912, 18.033163, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 2.11487e-05, -4.74672e-08, 2.19448e-10, -5.03837e-13, 0.0),
    11: (0.0, 3.62979e-05, -4.48579e-07, 2.76766e-09, -7.32635e-12, 2.28019e-15),
    12: (0.0, 4.2924e-05, -4.05961e-07, 2.90164e-09, -1.27839e-11, 3.16035e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8503096B2/example-1")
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
