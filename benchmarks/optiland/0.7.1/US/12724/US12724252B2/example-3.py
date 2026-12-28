"""US12724252B2/example-3: wide-angle lens, 9 elements, 18.4 mm, f/5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 18.4 / 5.71
HALF_FIELD = 50.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (130.766, 1.2, (1.727926, 49.17)),  # 1
    (7.203, 2.864, None),
    (14.601, 0.9, (1.49782, 82.57)),
    (8.389, 3.0, (1.749341, 42.57)),
    (27.175, 6.596, None),  # 5
    (INF, 0.7, None),
    (INF, 0.5, None),  # 7: stop
    (8.814, 1.749, (1.496997, 81.61)),
    (112.334, 0.442, None),
    (10.063, 1.308, (1.531131, 55.75)),  # 10
    (10.297, 0.5, None),
    (33.074, 3.477, (1.496997, 81.61)),
    (-7.477, 0.9, (1.619518, 36.33)),
    (-32.358, 7.308, None),
    (-9.518, 1.2, (1.882023, 37.22)),  # 15
    (-15.063, 4.787, None),
    (126.42, 3.455, (1.90043, 37.37)),
    (-100.736, 8.643947, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 1.0197e-06, -8.9402e-08, -2.7648e-10, 3.7893e-12),
    2: (0.0, -2.6735e-05, -6.0936e-07, 1.625e-09, -4.0421e-10),
    14: (0.0, 3.1906e-04, 4.8473e-06, 7.4277e-08, 3.264e-09),
    15: (0.0, 2.4482e-04, -2.4107e-06, 1.3351e-09, -4.9608e-12),
    16: (0.333, 2.7878e-04, -1.9504e-06, 8.178e-09, -8.9157e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724252B2/example-3")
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
