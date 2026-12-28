"""US9557537B2/example-9: wide-angle lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.2552, 0.6131, (1.491, 57.58)),  # 1: stop
    (-36.7451, 0.4379, None),
    (5.3268, 0.2627, (1.744, 44.78)),
    (2.7779, 1.5187, None),
    (-19.1614, 0.2686, (1.7725, 49.6)),  # 5
    (3.6375, 1.8873, None),
    (14.5241, 0.3504, (1.744, 44.78)),
    (5.0878, 0.7703, None),
    (7.6129, 0.3812, (1.51742, 52.43)),
    (30.7788, 2.3476, None),  # 10
    (15.925, 0.6208, (1.69895, 30.13)),
    (-12.1457, 0.3454, None),
    (8.2722, 0.8465, (1.51633, 64.14)),
    (-7.2779, 0.245, None),
    (-6.7722, 0.2189, (1.618, 63.33)),  # 15
    (3.0891, 0.8652, (1.51742, 52.43)),
    (-240.1098, 3.203, None),
    (6.0738, 0.3504, (1.80518, 25.42)),
    (3.3777, 0.6832, (1.48749, 70.23)),
    (-5.8123, 0.0367, None),  # 20
    (3.8371, 0.2189, (1.51633, 64.14)),
    (10.0217, 0.3464, None),
    (-3.8547, 0.3067, (1.7725, 49.6)),
    (2.1189, 0.0498, None),
    (2.5633, 0.5301, (1.51633, 64.14)),  # 25
    (22.0419, 0.0132, None),
    (2.4721, 0.7229, (1.48749, 70.23)),
    (-3.0536, 0.0262, None),
    (4.9187, 0.2189, (1.7725, 49.6)),
    (1.5246, 0.0132, None),  # 30
    (1.5642, 0.6269, (1.48749, 70.23)),
    (-8.7591, 3.7401, None),
    (INF, 0.2628, (1.50847, 61.19)),
    (INF, -0.006388, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 2.80299e-02, 2.18574e-02, -9.28485e-03, 6.92518e-04, 2.16638e-04, -1.57617e-05, -5.6986e-06, 1.90289e-07, 1.05039e-07, 6.9941e-09, -2.08566e-09),
    2: (-3.79783, 3.08611e-02, 1.39766e-02, -3.46566e-03, -6.29294e-04, -2.45412e-04, 9.20796e-05, 2.25762e-05, -1.63752e-07, -1.25281e-06, -3.91652e-07, 9.3666e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-9")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[31:-1])
)
print(json.dumps(out))
