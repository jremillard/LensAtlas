"""US12754396B2/example-4: wide-angle lens, 15 elements, 24.255 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 24.255 / 2.57
HALF_FIELD = 49.451

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.2175, 1.5, (1.72916, 54.7)),  # 1
    (16.706, 5.6016, None),
    (25.2846, 1.5, (1.4971, 81.6)),
    (16.51, 8.8149, None),
    (-65.43, 3.0, (1.497, 81.6)),  # 5
    (32.4648, 0.01, (1.56732, 42.8)),
    (32.4648, 10.0, (1.85883, 30)),
    (-145.8206, 4.5172, None),
    (-32.8229, 1.3858, (1.92119, 24)),
    (69.9332, 0.3, None),  # 10
    (30.262, 10.0, (1.81055, 41.1)),
    (-66.5662, 0.3, None),
    (32.6277, 1.2, (1.8061, 40.7)),
    (16.9507, 0.01, (1.56732, 42.8)),
    (16.9507, 7.6424, (1.55032, 75.5)),  # 15
    (-26.4613, 0.3, None),
    (INF, 3.1438, None),  # 17: stop
    (119.7767, 3.7752, (1.98612, 16.5)),
    (-95.9408, 0.5075, None),
    (-68.0151, 1.1013, (1.68948, 31)),  # 20
    (30.4434, 11.8047, None),
    (87.4337, 7.5669, (1.5941, 60.5)),
    (-31.7284, 6.3842, None),
    (-46.2888, 1.9279, (1.85451, 25.2)),
    (79.5184, 0.6012, None),  # 25
    (78.5429, 4.4518, (1.4971, 81.6)),
    (-67.0714, 15.8, None),
    (INF, 1.8, (1.5168, 64.2)),
    (INF, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.83677e-05, -2.93952e-07, 1.06406e-09, -1.59274e-12, 0.0),
    4: (0.0, 4.78445e-05, -3.0256e-07, -2.30155e-11, 4.95412e-12, -2.17819e-14),
    11: (0.0, 2.93102e-06, 2.75435e-08, 1.13087e-10, -1.09135e-12, 2.59004e-15),
    12: (0.0, 2.34937e-05, 3.85095e-08, 2.95715e-10, -1.44959e-12, 2.89494e-15),
    20: (0.0, -3.60797e-06, 6.21816e-08, -4.83458e-10, 1.66761e-12, 0.0),
    21: (0.0, -1.22726e-06, 5.64417e-08, -4.0715e-10, 1.11307e-12, 0.0),
    26: (0.0, -3.02665e-06, -9.2228e-09, 6.25652e-11, -1.62711e-13, 0.0),
    27: (0.0, 1.58645e-05, -1.12292e-08, 7.05748e-11, -1.5705e-13, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12754396B2/example-4")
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
# From surface 27, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[26:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
