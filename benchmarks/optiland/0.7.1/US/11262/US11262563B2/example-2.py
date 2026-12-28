"""US11262563B2/example-2: camera lens, 8 elements, 23.553 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 23.553 / 2.2
HALF_FIELD = 30.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.86309, 0.91, (1.66603, 32.43)),  # 1
    (10.503, 2.77, (1.883, 39.22)),
    (62.88959, 0.8, None),
    (INF, 6.6, None),  # 4: stop
    (-11.21771, 0.53, (1.81668, 24.17)),  # 5
    (39.06256, 4.233, (1.883, 39.22)),
    (-18.72483, 0.2, None),
    (36.26884, 5.8, (1.8061, 40.73)),
    (-25.62334, 1.05, None),
    (149.93212, 2.2, (1.51633, 64.06)),  # 10
    (58.82042, 6.171, None),
    (-13.34841, 0.6, (1.53, 49.37)),
    (-864.65562, 0.12, None),
    (79.35941, 2.0, (1.73227, 57.41)),
    (INF, 2.512, None),  # 15
    (INF, 1.3, (1.5168, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 1.6705793e-05, 5.1939541e-07, -6.2527373e-09, -3.2429676e-11, 2.2492654e-12, -2.6464418e-14, 7.9958127e-17, 5.4706112e-19, -3.1850412e-21),
    9: (0.0, 7.827548e-05, -1.6517835e-07, 1.2406097e-09, 9.0642044e-12, 3.0987069e-14, -1.4961496e-15, 2.6318927e-18, 2.1442625e-19, -1.4836551e-21),
    10: (0.0, 3.3793623e-05, -1.815253e-06, 1.8048115e-08, -4.6946102e-11, 1.0605989e-13, -8.5634348e-15, 1.8405033e-16, -1.0905465e-18, 1.1326509e-21),
    11: (0.0, -1.6845284e-05, -1.5047041e-06, 2.1174211e-08, -1.0806345e-10, -4.047275e-13, 6.4755033e-15, 6.3886866e-17, -7.4471571e-19, 1.665625e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262563B2/example-2")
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
# From surface 15, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
