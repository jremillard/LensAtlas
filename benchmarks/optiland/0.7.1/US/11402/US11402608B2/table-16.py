"""US11402608B2/table-16: camera lens, 12 elements, 83.42 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 83.42 / 1.46
HALF_FIELD = 14.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-184.081, 3.0, (1.53172, 48.9)),  # 1
    (104.088, 1.0, None),
    (89.756, 12.0, (1.43875, 95)),
    (-1724.425, 1.27, None),
    (221.435, 6.5, (1.8042, 46.5)),  # 5
    (538.326, 0.5, None),
    (100.834, 8.73, (1.43875, 95)),
    (-2765.032, 22.45, None),
    (46.774, 6.38, (1.883, 40.8)),
    (87.489, 2.88, None),  # 10
    (37.043, 9.09, (1.497, 81.6)),
    (163.588, 1.08, None),
    (191.57, 2.5, (1.673, 38.3)),
    (22.779, 8.91, None),
    (INF, 4.81, None),  # 15: stop
    (-42.372, 1.3, (1.673, 38.3)),
    (29.449, 9.45, (1.90043, 37.4)),
    (-76.395, 1.45, None),
    (-48.726, 1.3, (1.738, 32.3)),
    (35.168, 8.08, (1.83481, 42.7)),  # 20
    (-63.837, 0.25, None),
    (222.558, 3.27, (1.7725, 49.5)),
    (-177.978, 37.97, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.51805, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -6.615e-07, -7.014e-09, 6.562e-12, -3.779e-15, -8.162e-18),
    23: (0.0, 1.789e-06, -6.62e-09, 1.089e-11, -8.436e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-16")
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
