"""US12754396B2/example-6: wide-angle lens, 17 elements, 24.254 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 24.254 / 2.57
HALF_FIELD = 49.1591

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.7288, 1.9994, (1.717, 47.9)),  # 1
    (17.9975, 5.0223, None),
    (27.5285, 1.5251, (1.55332, 71.7)),
    (17.2868, 8.9464, None),
    (-207.5166, 2.3318, (1.497, 81.6)),  # 5
    (24.0131, 0.01, (1.56732, 42.8)),
    (24.0131, 7.6895, (1.834, 37.3)),
    (-370.137, 7.7419, None),
    (-35.5096, 2.747, (1.92119, 24)),
    (79.6626, 0.3146, None),  # 10
    (32.8168, 8.4621, (1.81055, 41.1)),
    (-98.4336, 1.5566, None),
    (INF, 1.0, None),  # 13: stop
    (45.3073, 1.5, (1.8061, 40.7)),
    (25.6459, 0.01, (1.56732, 42.8)),  # 15
    (25.6459, 6.9478, (1.55032, 75.5)),
    (-21.7239, 0.6247, None),
    (57.5634, 3.0174, (1.98612, 16.5)),
    (720.4919, 0.6405, None),
    (-1012.6856, 1.5664, (1.68948, 31)),  # 20
    (24.3856, 8.7034, None),
    (95.2172, 7.0487, (1.497, 81.6)),
    (-28.9091, 2.9657, None),
    (-83.3333, 2.5773, (1.6727, 32.2)),
    (435.6451, 3.1778, None),  # 25
    (-57.4624, 1.5338, (1.77047, 29.7)),
    (49.7518, 0.01, (1.56732, 42.8)),
    (49.7518, 6.6542, (1.55332, 71.7)),
    (-47.3146, 15.8, None),
    (INF, 1.8, (1.5168, 64.2)),  # 30
    (INF, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.61133e-05, -2.78762e-07, 8.84106e-10, -1.32897e-12, 0.0),
    4: (0.0, 3.61281e-05, -3.30742e-07, 3.68318e-10, 1.29978e-12, -9.28779e-15),
    11: (0.0, 1.0521e-05, 4.74583e-08, -2.1298e-11, -2.41604e-12, 7.15596e-15),
    12: (0.0, 4.05048e-05, 7.537e-08, 6.86741e-10, -5.86445e-12, 1.08705e-14),
    20: (0.0, -2.22411e-05, 2.20881e-07, -1.24239e-09, 2.8371e-12, 0.0),
    21: (0.0, -2.28049e-05, 2.11857e-07, -1.20427e-09, 2.64812e-12, 0.0),
    29: (0.0, 1.69445e-05, 3.03606e-09, -1.54491e-13, -1.87715e-14, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12754396B2/example-6")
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
# From surface 29, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[28:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
