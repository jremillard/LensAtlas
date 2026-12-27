"""US11714260B2/example-2: wide-angle lens, 11 elements, 20.6 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 20.6 / 1.85
HALF_FIELD = 46.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.658, 1.57, (1.48749, 70.2)),  # 1
    (17.433, 7.73, None),
    (82.62, 1.5, (1.48749, 70.2)),
    (22.068, 13.94, None),
    (28.055, 5.75, (1.90043, 37.4)),  # 5
    (-26.19, 1.0, (1.8, 29.8)),
    (-678.364, 6.06, None),
    (INF, 2.86, None),  # 8: stop
    (74.46, 1.4, (1.7725, 49.6)),
    (-3498.619, 2.98, None),  # 10
    (-20.479, 1.0, (1.85478, 24.8)),
    (30.759, 3.15, (1.497, 81.5)),
    (-76.152, 0.29, None),
    (107.343, 4.13, (1.58313, 59.4)),
    (-42.035, 0.15, None),  # 15
    (108.394, 4.96, (1.8515, 40.8)),
    (-35.438, 1.5, None),
    (-72.427, 1.84, (1.83481, 42.7)),
    (-45.108, 10.5, None),
    (-23.819, 1.57, (1.51742, 52.4)),  # 20
    (-53.298, 11.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 2.14904e-05, -6.26885e-09, 3.11936e-10, -1.9659e-12, 3.25155e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11714260B2/example-2")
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
