"""US11016274B2/embodiment-6: wide-angle lens, 13 elements, 17.83 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 17.83 / 1.7
HALF_FIELD = 50.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1136.931, 2.32, (1.58313, 59.4)),  # 1
    (22.749, 15.34, None),
    (74.032, 1.88, (1.9027, 31)),
    (32.21, 9.39, None),
    (-41.165, 1.55, (1.497, 81.5)),  # 5
    (91.886, 5.92, (1.90043, 37.4)),
    (-90.508, 0.5, None),
    (63.384, 5.75, (1.9027, 31)),
    (-128.499, 2.52, None),
    (125.91, 4.66, (1.816, 46.6)),  # 10
    (-46.62, 1.5, (1.51742, 52.4)),
    (19.625, 4.84, None),
    (-76.613, 1.68, (1.56732, 42.8)),
    (76.613, 0.2, None),
    (23.374, 7.18, (1.497, 81.5)),  # 15
    (-72.695, 1.24, None),
    (INF, 2.0, None),  # 17: stop
    (-94.929, 7.57, (1.497, 81.5)),
    (-15.574, 1.28, (1.8919, 37.1)),
    (-150.999, 0.19, None),  # 20
    (45.933, 9.38, (1.497, 81.5)),
    (-24.756, 0.2, None),
    (4276.573, 5.58, (1.51633, 64.1)),
    (-41.214, 41.36, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 7.10659e-04, -1.43631e-05, -6.59966e-07, 2.8368e-09, 4.40268e-09, -2.55113e-10, 6.34594e-12, -8.65537e-14, 1.33335e-15, -3.98936e-17, 1.27279e-20, 1.00617e-19, -4.24417e-21, 5.53976e-23),
    2: (0.0, 9.30501e-04, -8.46935e-05, 1.12556e-05, -1.35642e-06, 9.15283e-08, -2.45578e-09, -7.26938e-11, 3.31914e-12, 3.81277e-13, -3.05445e-14, 9.69473e-16, -3.60729e-17, 1.50361e-18, -2.4881e-20),
    4: (-0.89398, 0.0, 2.09271e-05, 0.0, 7.65116e-08, 0.0, -3.83676e-10, 0.0, 3.40334e-12, 0.0, -6.854e-15, 0.0, 0.0, 0.0, 0.0),
    8: (-4.19503, 1.01824e-04, -4.17127e-05, 1.18492e-05, -1.64828e-06, 7.56276e-08, 1.05162e-08, -1.73354e-09, 6.88682e-11, 5.95968e-12, -1.00599e-12, 7.45637e-14, -3.53901e-15, 1.02461e-16, -1.34229e-18),
    23: (-218049000.0, 0.0, -1.93727e-05, 0.0, 6.69563e-09, 0.0, -7.31034e-10, 0.0, 1.01393e-11, 0.0, -8.18714e-14, 0.0, 3.32855e-16, 0.0, -5.39375e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11016274B2/embodiment-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
