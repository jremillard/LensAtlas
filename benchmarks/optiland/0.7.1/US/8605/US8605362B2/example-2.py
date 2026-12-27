"""US8605362B2/example-2: camera lens, 19 elements, 10.3 mm, f/4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 10.3 / 4.7
HALF_FIELD = 39.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (93.1619, 1.8, (1.85026, 32.35)),  # 1
    (39.5859, 8.0, (1.49782, 82.51)),
    (-284.0151, 0.1, None),
    (36.554, 5.0, (1.729157, 54.66)),
    (159.4459, 0.8, None),  # 5
    (127.6881, 1.0, (1.816, 46.62)),
    (12.0348, 5.06, None),
    (-49.9978, 0.8, (1.816, 46.62)),
    (29.2932, 0.2, None),
    (18.9882, 4.0, (1.84666, 23.78)),  # 10
    (-37.9737, 0.471, None),
    (-28.9543, 1.0, (1.834807, 42.72)),
    (48.3879, 29.606, None),
    (INF, 0.0, None),  # 14: stop
    (37.6996, 0.8, (1.834, 37.16)),  # 15
    (17.4219, 2.5, (1.59319, 67.9)),
    (-25.8437, 0.1, None),
    (20.8989, 2.5, (1.518601, 69.97)),
    (-16.6811, 0.8, (1.84666, 23.78)),
    (-31.8438, 0.855, None),  # 20
    (-36.491, 0.8, (1.834807, 42.72)),
    (29.3199, 0.896, None),
    (-27.0631, 0.8, (1.834807, 42.72)),
    (18.2268, 1.8, (1.84666, 23.78)),
    (-34.6409, 18.465, None),  # 25
    (-50.1069, 2.0, (1.49782, 82.51)),
    (-19.1363, 0.2, None),
    (96.2015, 1.0, (1.834807, 42.72)),
    (23.1567, 4.0, (1.49782, 82.51)),
    (-46.1208, 0.211, None),  # 30
    (23.5512, 3.0, (1.49782, 82.51)),
    (-152.9275, 9.791, None),
    (-37.8588, 1.0, (1.84666, 23.78)),
    (-283.7365, 19.325297, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (7.8617, 1.8079e-07, -6.06139e-09, 4.62589e-11, -2.2012e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8605362B2/example-2")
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
