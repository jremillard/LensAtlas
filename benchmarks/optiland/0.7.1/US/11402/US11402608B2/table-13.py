"""US11402608B2/table-13: camera lens, 12 elements, 82.46 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 82.46 / 1.46
HALF_FIELD = 14.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-197.073, 3.0, (1.60342, 38)),  # 1
    (122.435, 1.0, None),
    (99.047, 10.18, (1.497, 81.6)),
    (1864.707, 3.57, None),
    (204.358, 5.04, (1.90366, 31.3)),  # 5
    (545.192, 0.79, None),
    (109.638, 7.76, (1.497, 81.6)),
    (2171.489, 21.35, None),
    (46.114, 6.79, (1.883, 40.8)),
    (93.856, 0.3, None),  # 10
    (37.318, 10.61, (1.43875, 95)),
    (226.504, 0.83, None),
    (243.524, 2.5, (1.673, 38.3)),
    (22.574, 9.11, None),
    (INF, 4.9, None),  # 15: stop
    (-41.781, 1.3, (1.673, 38.3)),
    (29.037, 8.96, (1.8919, 37.1)),
    (-74.538, 1.47, None),
    (-47.938, 1.3, (1.738, 32.3)),
    (34.791, 8.4, (1.83481, 42.7)),  # 20
    (-63.765, 0.25, None),
    (208.307, 3.62, (1.6968, 55.5)),
    (-138.388, 37.97, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.507758, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.01e-06, -7.022e-09, 7.043e-12, -5.523e-15, -4.109e-18),
    23: (0.0, 1.762e-06, -6.4e-09, 1.058e-11, -6.034e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-13")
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
