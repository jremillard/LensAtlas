"""US10379325B2/example-3: camera lens, 12 elements, 48.5 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 48.5 / 1.25
HALF_FIELD = 24.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (144.139, 3.0, (1.58313, 59.38)),  # 1
    (42.089, 19.77, None),
    (-53.697, 1.7, (1.68118, 33.06)),
    (174.909, 1.32, None),
    (335.601, 9.54, (1.95375, 32.32)),  # 5
    (-77.157, 0.15, None),
    (54.381, 14.83, (1.497, 81.54)),
    (-98.194, 1.7, (1.6531, 35.34)),
    (-309.433, 9.28, None),
    (38.536, 11.38, (1.85135, 40.1)),  # 10
    (757.224, 2.94, None),
    (342.647, 2.0, (1.70771, 31.16)),
    (27.587, 8.58, None),
    (INF, 7.11, None),  # 14: stop
    (-30.487, 1.2, (1.66565, 35.64)),  # 15
    (45.98, 8.79, (1.85135, 40.1)),
    (-51.66, 0.15, None),
    (-86.775, 6.25, (1.76385, 48.51)),
    (-30.573, 1.2, (1.72959, 32.26)),
    (-150.044, 0.15, None),  # 20
    (166.556, 7.96, (1.59522, 67.74)),
    (-41.572, 38.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -4.96594e-07, -1.20686e-09, 2.28496e-12, -3.08411e-15, 1.37932e-18),
    10: (0.0, 2.32465e-07, -3.19874e-11, 1.12169e-12, -1.72974e-15, 2.47313e-18),
    11: (0.0, 1.6273e-06, -1.56297e-09, 2.66301e-12, -2.32843e-15, 8.02932e-19),
    17: (0.0, 4.94122e-06, 5.30617e-09, -8.3019e-12, 2.55435e-14, -1.88171e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10379325B2/example-3")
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
