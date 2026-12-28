"""US12386162B2/example-16: camera lens, 13 elements, 36.5 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 36.5 / 1.86
HALF_FIELD = 30.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-133.60683, 2.0, (1.71736, 29.6)),  # 1
    (32.5462, 8.076, None),
    (388.71645, 2.5, (1.48749, 70.3)),
    (65.47753, 4.0, (1.94595, 18)),
    (219.57835, 0.1, None),  # 5
    (57.60424, 7.0, (1.603, 65.4)),
    (-387.08519, 6.523, None),
    (44.24367, 6.0, (1.7725, 49.6)),
    (-104.5283, 0.2, None),
    (31.0949, 9.0, (1.59319, 67.9)),  # 10
    (-42.99037, 1.5, (1.6727, 32.2)),
    (20.68411, 5.399, None),
    (INF, 6.258, None),  # 13: stop
    (INF, 3.0, None),
    (-23.39527, 1.0, (1.6727, 32.2)),  # 15
    (-374.05277, 0.224, None),
    (89.21164, 4.0, (1.77377, 47.2)),
    (-62.00927, 1.388, None),
    (-586.47623, 4.5, (1.59319, 67.9)),
    (-38.88857, 0.5, None),  # 20
    (-100.0, 5.5, (1.59319, 67.9)),
    (-29.94109, 0.509, None),
    (59.66877, 3.0, (1.94595, 18)),
    (59.44379, 6.722, None),
    (-32.82899, 1.5, (1.64769, 33.7)),  # 25
    (-177.92654, 7.0, None),
    (INF, 1.6, (1.5168, 63.9)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.04917e-06, -1.42831e-09, 4.66129e-12, -6.33796e-15),
    17: (0.0, 1.6596e-05, 5.96989e-08, -6.57382e-11, 1.19611e-13),
    18: (0.0, 2.95825e-05, 7.91633e-08, 0.0, 0.0),
    25: (0.0, 4.39415e-06, -1.10198e-08, 5.26933e-11, -1.66739e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-16")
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
# From surface 26, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[25:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
