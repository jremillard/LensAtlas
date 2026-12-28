"""US9201219B2/table-55: camera lens, 10 elements, 90.38 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 90.38 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2000.0, 2.5, (1.7433, 49.2)),  # 1
    (46.299, 13.572, None),
    (62.822, 7.666, (1.834, 37.3)),
    (-1465.488, 3.02, None),
    (71.409, 7.181, (1.497, 81.6)),  # 5
    (-125.149, 8.61, None),
    (-96.328, 1.8, (1.64769, 33.8)),
    (188.921, 3.791, None),
    (INF, 6.967, None),  # 9: stop
    (-34.872, 2.0, (1.62004, 36.3)),  # 10
    (204.907, 8.635, (1.497, 81.6)),
    (-34.89, 2.581, None),
    (141.154, 4.958, (1.6935, 53.2)),
    (-104.307, 9.26, None),
    (-560.621, 1.65, (1.58144, 40.9)),  # 15
    (82.691, 3.097, None),
    (124.997, 5.295, (1.8061, 33.3)),
    (-75.92, 5.914, None),
    (-59.08, 1.65, (1.6398, 34.6)),
    (251.608, 67.441787, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.048e-06, 3.393e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-55")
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
