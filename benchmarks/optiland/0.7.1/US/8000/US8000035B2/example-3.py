"""US8000035B2/example-3: camera lens, 12 elements, 24.7 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 24.7 / 1.44
HALF_FIELD = 41.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (70.0, 2.6, (1.804, 46.57)),  # 1
    (27.46, 6.04, None),
    (45.0, 2.1, (1.772499, 49.6)),
    (33.68, 0.2, (1.55389, 38.09)),
    (28.6, 6.5, None),  # 5
    (71.73, 1.6, (1.496999, 81.54)),
    (36.88, 8.58, None),
    (59.2, 6.5, (1.90366, 31.31)),
    (-201.97, 8.7, None),
    (-112.04, 1.3, (1.804, 46.57)),  # 10
    (85.44, 0.2, None),
    (35.99, 7.58, (1.816, 46.62)),
    (-54.18, 1.3, (1.86074, 23.06)),
    (-100.1, 9.48, None),
    (INF, 7.0, None),  # 15: stop
    (-20.45, 1.3, (1.84666, 23.78)),
    (59.55, 6.0, (1.79668, 45.34)),
    (-53.33, 2.11, None),
    (-1673.35, 5.2, (1.772499, 49.6)),
    (-36.24, 0.2, None),  # 20
    (-71.75, 4.87, (1.804, 46.57)),
    (-30.85, 38.081754, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-1.0, -2.6481e-08, -8.9644e-09, 2.4197e-11, -4.4666e-14, 2.4401e-17),
    18: (0.0192, 1.7277e-05, 1.7819e-08, -4.0724e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8000035B2/example-3")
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
