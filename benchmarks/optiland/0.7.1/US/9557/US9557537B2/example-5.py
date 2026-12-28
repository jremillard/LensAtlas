"""US9557537B2/example-5: wide-angle lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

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
    (-6.2087, 0.6086, (1.491, 57.58)),  # 1: stop
    (-36.4724, 0.8669, None),
    (6.7712, 0.2607, (1.744, 44.78)),
    (2.5167, 1.4877, None),
    (-11.0026, 0.2608, (1.7725, 49.6)),  # 5
    (7.969, 2.548, None),
    (53.8672, 0.2608, (1.744, 44.78)),
    (5.6183, 1.0009, None),
    (-82.4081, 0.3261, (1.51742, 52.43)),
    (-10.4968, 1.3908, None),  # 10
    (10.4154, 0.5956, (1.69895, 30.13)),
    (-16.3905, 0.254, None),
    (10.1906, 0.7541, (1.51633, 64.14)),
    (-6.5577, 0.2319, None),
    (-6.3269, 0.2173, (1.618, 63.33)),  # 15
    (2.8482, 0.8982, (1.51742, 52.43)),
    (-29.007, 3.4233, None),
    (7.1973, 0.2173, (1.80518, 25.42)),
    (3.9632, 0.6474, (1.48749, 70.23)),
    (-5.0606, 0.0481, None),  # 20
    (3.3043, 0.2173, (1.48749, 70.23)),
    (6.7174, 0.3775, None),
    (-3.8789, 0.2174, (1.7725, 49.6)),
    (2.1612, 0.0549, None),
    (2.6188, 0.4201, (1.48749, 70.23)),  # 25
    (45.2489, 0.013, None),
    (2.4625, 0.73, (1.51633, 64.14)),
    (-3.2804, 0.026, None),
    (5.3565, 0.2173, (1.804, 46.57)),
    (1.5329, 0.0131, None),  # 30
    (1.5732, 0.607, (1.48749, 70.23)),
    (-8.6941, 3.8869, None),
    (INF, 0.2608, (1.50847, 61.19)),
    (INF, -0.008245, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 2.53891e-02, 2.36773e-02, -9.62687e-03, 6.32895e-04, 2.39436e-04, -1.30206e-05, -6.20677e-06, 8.06777e-08, 1.01798e-07, 3.6012e-09, -9.15384e-10),
    2: (-3.79783, 2.74749e-02, 1.74702e-02, -4.60556e-03, -5.11808e-04, -2.34153e-04, 9.97935e-05, 2.37665e-05, -8.85441e-07, -1.37785e-06, -4.34891e-07, 1.11337e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-5")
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
