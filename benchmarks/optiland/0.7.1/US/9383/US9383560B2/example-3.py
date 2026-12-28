"""US9383560B2/example-3: camera lens, 16 elements, 1 mm, f/1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 1.61
HALF_FIELD = 35.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.784, 0.2476, (1.491, 57.58)),  # 1: stop
    (7.99, 0.2261, None),
    (2.895, 0.1392, (1.497, 81.54)),
    (1.7291, 0.8282, None),
    (INF, 0.1289, (1.58913, 61.14)),  # 5
    (11.1718, 0.3375, None),
    (-4.2294, 0.1186, (1.69895, 30.13)),
    (3.8682, 2.3432, None),
    (-47.8392, 0.3496, (1.7859, 44.2)),
    (-4.9583, 0.0625, None),  # 10
    (5.0622, 0.31, (1.804, 46.57)),
    (27.803, 0.601, None),
    (3.8589, 0.4383, (1.7725, 49.6)),
    (-7.3021, 0.1239, (1.56384, 60.67)),
    (7.3788, 0.6821, None),  # 15
    (-10.0913, 0.1039, (1.713, 53.87)),
    (4.0912, 1.4715, None),
    (4.1957, 0.0605, (1.80518, 25.42)),
    (2.3274, 0.0804, None),
    (5.9084, 0.2063, (1.7859, 44.2)),  # 20
    (-3.6379, 0.0988, None),
    (-1.7201, 0.0913, (1.7552, 27.51)),
    (2.4768, 0.3439, (1.618, 63.33)),
    (-2.5252, 0.3825, None),
    (7.3269, 0.305, (1.497, 81.54)),  # 25
    (-4.1728, 0.0155, None),
    (20.196, 0.1676, (1.80518, 25.42)),
    (-20.7146, 0.1132, None),
    (7.9827, 0.3056, (1.713, 53.87)),
    (-4.6811, 0.7994, None),  # 30
    (INF, 1.4956, (1.51633, 64.14)),
    (INF, 0.035427, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A15
    1: (87.9885, 1.33243e-02, -1.97178e-03, -1.72635e-04, -4.52789e-04, 4.03943e-05, -4.91652e-06, 1.87561e-06, -2.63632e-06, 1.58183e-06, -1.45694e-07, -1.30284e-07, -1.41964e-08),
    2: (-0.558687, 3.09175e-03, 3.64395e-04, -3.38774e-04, -5.97589e-04, -3.20819e-04, 1.65023e-04, -3.31414e-06, -3.86767e-06, 5.03858e-07, -7.53136e-08, 1.60581e-07, -7.6097e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9383560B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
