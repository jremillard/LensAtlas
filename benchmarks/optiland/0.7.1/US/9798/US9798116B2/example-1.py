"""US9798116B2/example-1: miniature camera lens, 5 elements, 4.25 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.25 / 2.3
HALF_FIELD = 35.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.205, None),  # 1: stop
    (1.858, 0.539, (1.544, 55.57)),
    (-90.0, 0.071, None),
    (INF, 0.2, (1.535, 55.66)),
    (INF, 0.021, None),  # 5
    (2.762, 0.2, (1.635, 23.97)),
    (1.568, 0.449, None),
    (-49.915, 0.363, (1.544, 55.57)),
    (-2.607, 0.378, None),
    (-0.878, 0.417, (1.614, 25.58)),  # 10
    (-1.196, 0.1, None),
    (2.778, 1.157, (1.544, 55.57)),
    (1.906, 0.28, None),
    (INF, 0.3, (1.563, 51.3)),
    (INF, 0.785, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.57e-02, 3.148e-02, -6.597e-02, -2.043e-02, 8.918e-02, -6.655e-02, 0.0),
    3: (0.0, -8.669e-02, 8.816e-02, -8.687e-02, -2.255e-02, 4.768e-02, -2.451e-02, 0.0),
    4: (0.0, 1.921e-03, -7.954e-03, -6.724e-03, -4.384e-04, 0.0, 0.0, 0.0),
    5: (0.0, 5.299e-04, 1.051e-02, -6.687e-03, -1.264e-02, 0.0, 0.0, 0.0),
    6: (-41.56, -1.206e-01, 1.286e-01, 3.982e-02, -1.296e-01, 3.503e-02, 1.695e-02, 0.0),
    7: (-10.68, -1.362e-02, 3.824e-02, 1.35e-01, -2.363e-01, 1.51e-01, -2.738e-02, 0.0),
    8: (0.0, -1.076e-01, -3.004e-02, 3.611e-02, -6.063e-03, 1.702e-02, 6.292e-02, -4.209e-02),
    9: (3.581, -1.638e-02, -4.221e-02, 3.786e-02, 4.558e-02, -1.558e-03, 6.163e-04, 0.0),
    10: (-3.899, -5.435e-02, -1.49e-02, 1.137e-01, -4.709e-02, -5.391e-03, 3.333e-03, -1.655e-04),
    11: (-0.8168, 1.273e-01, -4.88e-02, 1.994e-02, 1.099e-02, -2.911e-03, -2.719e-03, 7.487e-04),
    12: (-24.76, -1.233e-01, 6.75e-02, -4.172e-02, 2.106e-02, -5.895e-03, 8.248e-04, -4.592e-05),
    13: (-10.31, -4.748e-02, 1.762e-02, -7.368e-03, 2.149e-03, -3.892e-04, 3.848e-05, -1.572e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9798116B2/example-1")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
