"""US11714260B2/example-4: wide-angle lens, 11 elements, 20.5 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 20.5 / 1.85
HALF_FIELD = 46.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.195, 1.57, (1.48749, 70.2)),  # 1
    (18.918, 7.01, None),
    (105.995, 1.5, (1.48749, 70.2)),
    (25.853, 14.19, None),
    (29.535, 4.41, (1.90043, 37.4)),  # 5
    (-40.982, 1.0, (1.8, 29.8)),
    (-398.457, 6.44, None),
    (INF, 2.93, None),  # 8: stop
    (96.281, 1.33, (1.7725, 49.6)),
    (-501.436, 2.99, None),  # 10
    (-19.791, 1.0, (1.85478, 24.8)),
    (31.208, 4.04, (1.497, 81.5)),
    (-38.215, 0.15, None),
    (99.997, 3.68, (1.58313, 59.4)),
    (-55.869, 0.45, None),  # 15
    (418.363, 5.3, (1.8515, 40.8)),
    (-28.156, 1.5, None),
    (-110.776, 1.87, (1.83481, 42.7)),
    (-57.108, 10.5, None),
    (-23.854, 1.57, (1.51742, 52.4)),  # 20
    (-72.046, 11.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -1.52854e-05, -2.71853e-08, -4.82286e-10, 0.0, 0.0),
    15: (0.0, 1.02317e-05, -5.45429e-08, -1.79351e-10, -8.19774e-13, -9.61042e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11714260B2/example-4")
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
