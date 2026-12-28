"""US12591114B2/table-15: camera lens, 7 elements, 14.46 mm, f/1.645. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14.46 / 1.645
HALF_FIELD = 15.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-19.5627, 1.7534, (1.63, 35.71)),  # 1
    (50.5661, 1.3, None),
    (19.2849, 3.6768, (1.68, 31.09)),
    (70.1367, 0.3124, None),
    (INF, 0.3501, None),  # 5: stop
    (14.141, 4.8294, (1.44, 95.1)),
    (-14.141, 0.1, None),
    (10.3861, 3.4683, (1.59, 61.25)),
    (44.4133, 0.9, (1.69, 31.16)),
    (8.5607, 3.5122, (1.69, 53.35)),  # 10
    (11.4416, 1.856, None),
    (-91.6396, 2.8916, (1.68, 31.09)),
    (18.1821, 1.0, None),
    (INF, 0.55, (1.52, 64.21)),
    (INF, 1.5749, None),  # 15
    (INF, 0.5, (1.52, 64.21)),
    (INF, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-1.9883, -7.8123e-05, -4.2778e-06, -1.7038e-10, 1.8096e-09, -8.7209e-12, -2.8868e-12, 5.7061e-14),
    4: (-126.1065, 5.166e-05, -4.4125e-06, 5.7603e-08, -1.4782e-09, 9.8617e-11, -2.6412e-12, 2.0821e-14),
    12: (111.7484, -2.1236e-03, 4.6351e-06, -2.6601e-06, 1.7262e-07, 2.3326e-09, -4.2426e-10, 7.1339e-12),
    13: (0.4386, -1.1904e-03, -9.9344e-06, 4.8754e-06, -4.7095e-07, 2.4134e-08, -5.2654e-10, 2.7616e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591114B2/table-15")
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
# From surface 13, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[12:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
