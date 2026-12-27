"""US12455431B2/example-3: wide-angle lens, 8 elements, 6.795 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 6.795 / 2.88
HALF_FIELD = 49.289

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.089, 0.4, (1.8061, 33.3)),  # 1
    (3.222, 2.8, None),
    (-7.163, 0.35, (1.51742, 52.2)),
    (6.932, 1.53, (1.95375, 32.3)),
    (-10.766, 0.81, None),  # 5
    (INF, 0.96, None),  # 6: stop
    (9.525, 2.36, (1.4971, 81.6)),
    (-10.752, 0.11, None),
    (-10.304, 0.35, (1.80809, 22.8)),
    (10.304, 0.28, None),  # 10
    (7.838, 1.66, (1.85135, 40.1)),
    (-9.229, 1.81, None),
    (-37.501, 0.4, (1.80809, 22.8)),
    (15.368, 2.24, None),
    (27.898, 2.41, (1.6355, 23.9)),  # 15
    (-42.069, 0.5, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.71, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 1.2, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -2.51395e-03, 2.21434e-04, -1.51537e-04, 2.79256e-05, -2.99479e-06, 0.0),
    8: (0.0, -1.50953e-02, 1.69573e-03, -1.22171e-04, 0.0, 0.0, 0.0),
    11: (0.0, -7.10328e-03, 5.30705e-04, -1.37005e-05, -3.50415e-07, 0.0, 0.0),
    12: (0.0, 8.78035e-04, -2.63596e-04, 3.43946e-05, -1.28653e-06, 0.0, 0.0),
    15: (0.0, 1.69451e-03, -1.75727e-04, 9.58955e-06, -2.69538e-07, 3.89994e-09, -2.32853e-11),
    16: (0.0, 2.18456e-03, -1.87718e-04, 6.93398e-06, -1.15675e-07, 7.1819e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455431B2/example-3")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
