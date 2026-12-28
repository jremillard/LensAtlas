"""US8000035B2/table-1: camera lens, 11 elements, 24.7 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 24.7 / 1.44
HALF_FIELD = 41.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.18, 2.6, (1.804, 46.57)),  # 1
    (27.0, 6.23, None),
    (45.0, 2.3, (1.772499, 49.6)),
    (28.8, 6.75, None),
    (97.97, 1.6, (1.496999, 81.54)),  # 5
    (47.69, 7.4, None),
    (62.34, 6.1, (1.90366, 31.31)),
    (-167.37, 9.0, None),
    (-101.31, 1.2, (1.804, 46.57)),
    (83.83, 0.56, None),  # 10
    (37.28, 7.84, (1.816, 46.62)),
    (-44.22, 1.2, (1.784723, 25.68)),
    (-97.41, 9.4, None),
    (INF, 7.3, None),  # 14: stop
    (-20.21, 1.2, (1.805181, 25.46)),  # 15
    (58.98, 8.0, (1.816, 46.62)),
    (-52.18, 1.91, None),
    (676.8, 6.57, (1.729157, 54.68)),
    (-32.13, 0.2, None),
    (-56.11, 4.21, (1.729157, 54.68)),  # 20
    (-32.58, 38.104323, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 1.494e-06, -4.0717e-09, 1.2349e-11, -2.3711e-14, 1.0852e-17),
    17: (0.0192, 1.5774e-05, 1.574e-08, -3.0658e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8000035B2/table-1")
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
