"""US11835790B2/example-1: camera lens, 19 elements, 34 mm, f/1.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 34 / 1.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (-291.138, 2.5, (1.48749, 70.2)),  # 1
    (28.268, 8.06, None),
    (166.122, 4.37, (1.883, 40.8)),
    (-205.77, 6.06, None),
    (-40.823, 2.2, (1.57501, 41.5)),  # 5
    (105.778, 16.34, (1.883, 40.8)),
    (-55.541, 1.62, None),
    (-41.251, 2.5, (1.69895, 30.1)),
    (-227.662, 0.2, None),
    (80.371, 7.02, (1.83481, 42.7)),  # 10
    (-123.358, 10.77, None),
    (106.282, 5.82, (1.91082, 35.3)),
    (-98.258, 0.2, None),
    (-135.08, 6.45, (1.53775, 74.7)),
    (-35.249, 1.8, (1.66565, 35.6)),  # 15
    (333.514, 2.04, None),
    (INF, 4.03, None),  # 17: stop
    (-58.404, 1.2, (1.66565, 35.6)),
    (20.739, 1.0, (1.60401, 20.8)),
    (21.666, 12.82, (1.59522, 67.7)),  # 20
    (-60.626, 1.38, None),
    (-41.075, 1.5, (1.66565, 35.6)),
    (-114.441, 0.2, None),
    (53.695, 7.43, (1.91082, 35.3)),
    (-62.165, 0.2, None),  # 25
    (-491.244, 5.36, (1.53775, 74.7)),
    (-39.325, 1.5, (1.66565, 35.6)),
    (121.753, 2.08, None),
    (-201.558, 1.5, (1.66565, 35.6)),
    (38.683, 3.7, (1.91082, 35.3)),  # 30
    (67.666, 1.94, None),
    (72.504, 3.84, (1.854, 40.4)),
    (-240.907, 18.33, None),
    (INF, 1.3, (1.559, 60)),
    (INF, 0.66, None),  # 35
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.93985e-06, -5.90058e-10, 1.37812e-12, 0.0),
    2: (0.0, -3.17484e-06, -4.46107e-09, 6.68835e-13, 0.0),
    32: (0.0, -7.62588e-06, -1.0485e-08, -1.12851e-10, 3.25087e-13),
    33: (0.0, 2.00325e-06, -8.08877e-09, -1.03389e-10, 3.22321e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11835790B2/example-1")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[32:-1])
)
print(json.dumps(out))
