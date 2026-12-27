"""US11714260B2/example-3: camera lens, 11 elements, 24.72 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 24.72 / 1.85
HALF_FIELD = 41.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (352.223, 1.57, (1.51633, 64.1)),  # 1
    (16.734, 15.32, None),
    (32.834, 3.88, (1.91082, 35.3)),
    (-101.361, 2.45, None),
    (-173.026, 3.85, (1.90043, 37.4)),  # 5
    (-20.106, 1.0, (1.72825, 28.5)),
    (92.116, 2.92, None),
    (INF, 3.4, None),  # 8: stop
    (70.143, 1.65, (1.6779, 55.3)),
    (-252.397, 3.51, None),  # 10
    (-15.958, 1.0, (1.85478, 24.8)),
    (71.9, 3.99, (1.497, 81.5)),
    (-28.609, 0.15, None),
    (162.276, 5.15, (1.91082, 35.3)),
    (-27.659, 0.15, None),  # 15
    (-83.02, 2.5, (1.5311, 55.9)),
    (-48.642, 2.56, None),
    (-79.703, 2.09, (1.72916, 54.7)),
    (-45.71, 10.3, None),
    (-24.031, 2.55, (1.51742, 52.4)),  # 20
    (-44.953, 11.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, 1.70126e-05, -2.50325e-09, 1.03885e-10, -5.41918e-13, 1.15952e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11714260B2/example-3")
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
