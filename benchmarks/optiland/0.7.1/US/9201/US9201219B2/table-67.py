"""US9201219B2/table-67: camera lens, 10 elements, 90.14 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 90.14 / 2.88
HALF_FIELD = 21.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2000.0, 2.5, (1.7725, 49.6)),  # 1
    (45.692, 11.54, None),
    (59.646, 7.49, (1.72342, 38)),
    (-677.375, 3.02, None),
    (61.512, 11.0, (1.497, 81.6)),  # 5
    (-123.115, 9.62, None),
    (-102.04, 1.8, (1.56732, 42.8)),
    (114.686, 4.26, None),
    (INF, 7.43, None),  # 9: stop
    (-32.034, 2.0, (1.71736, 29.5)),  # 10
    (362.902, 8.64, (1.497, 81.6)),
    (-32.023, 0.25, None),
    (78.013, 5.85, (1.80139, 45.5)),
    (-125.242, 5.5, None),
    (300.258, 1.65, (1.72825, 28.3)),  # 15
    (59.337, 3.91, None),
    (117.738, 5.3, (1.84666, 23.8)),
    (-79.123, 5.28, None),
    (-64.463, 1.65, (1.69895, 30)),
    (163.152, 68.824788, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.246e-06, 7.829e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-67")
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
