"""US9195034B2/example-2: camera lens, 14 elements, 1 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent
EPD = 1 / 1.7
HALF_FIELD = 42.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.5313, 0.5422, (1.491, 57.58)),  # 1
    (-32.4926, 0.5862, None),
    (5.6888, 0.1782, (1.618, 63.33)),
    (1.6301, 1.2614, None),
    (-3.2295, 0.1492, (1.7725, 49.6)),  # 5
    (4.8073, 0.7384, None),
    (9.0892, 0.1367, (1.7552, 27.51)),
    (2.8497, 1.3279, (1.70154, 41.24)),
    (-4.6773, 1.9525, None),
    (4.6246, 0.7603, (1.62041, 60.29)),  # 10
    (-9.2442, 1.0917, None),
    (INF, 1.573, None),  # 12: stop
    (-2.1123, 0.0929, (1.7725, 49.6)),
    (5.21, 0.1295, None),
    (2.9854, 0.5059, (1.56732, 42.82)),  # 15
    (-2.8702, 0.4191, None),
    (8.8617, 0.6972, (1.48749, 70.23)),
    (-1.7401, 0.0115, None),
    (-1.703, 0.1403, (1.7725, 49.6)),
    (2.7769, 0.6552, (1.497, 81.54)),  # 20
    (-3.0533, 0.031, None),
    (7.0838, 0.6949, (1.497, 81.54)),
    (-2.5543, 0.1398, (1.84666, 23.78)),
    (-4.071, 0.031, None),
    (3.8327, 0.5062, (1.58913, 61.14)),  # 25
    (-15.2348, 1.1958, None),
    (INF, 2.2462, (1.51633, 64.14)),
    (INF, 0.000158, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.2, 2.9597e-02, 3.74571e-02, -1.52517e-02, 1.11721e-03, 4.54244e-04, -3.1417e-05, -1.27554e-05, -1.02943e-07, 1.82316e-07, 1.39372e-08),
    2: (-3.79783, 3.55774e-02, 1.91154e-02, -2.95106e-03, -1.493e-03, -2.33958e-04, 2.50818e-05, 2.46706e-05, 4.20262e-06, 8.03585e-07, -5.63873e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195034B2/example-2")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
