"""US9791678B2/example-2: camera lens, 12 elements, 18.5 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 18.5 / 4.14
HALF_FIELD = 39.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.2359, 1.5, (1.84666, 23.78)),  # 1
    (30.6944, 4.3, (1.755, 52.29)),
    (356.9766, 1.86219, None),
    (72.4189, 1.0, (1.816, 46.63)),
    (10.5122, 3.3, None),  # 5
    (-43.151, 1.0, (1.816, 46.63)),
    (19.0384, 0.5, None),
    (15.5655, 3.5, (1.85026, 32.35)),
    (-17.541, 1.0, (1.755, 52.29)),
    (51.2872, 10.30074, None),  # 10
    (INF, 0.528, None),  # 11: stop
    (13.6167, 2.0, (1.618, 63.38)),
    (43.7716, 0.066, None),
    (12.6174, 3.0, (1.49782, 82.56)),
    (-20.2019, 1.0, (1.85026, 32.35)),  # 15
    (47.9127, 3.5409, None),
    (-16.8042, 1.6, (1.5168, 64.12)),
    (-12.4769, 0.1, None),
    (11.3233, 2.0, (1.5168, 64.12)),
    (34.3216, 0.6, None),  # 20
    (60.0, 1.0, (1.58913, 61.18)),
    (17.6665, 27.184377, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.451, 6.23785e-05, 8.93712e-07, -3.43635e-09, 1.85114e-10),
    21: (-143.7, -1.88342e-04, -3.20208e-06, 4.51585e-08, -4.69074e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9791678B2/example-2")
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
