"""US9323031B2/example-6: wide-angle lens, 7 elements, 2.11 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 2.11 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (144.1777, 1.09, (1.7433, 49.33)),  # 1
    (3.988, 1.3, None),
    (8.9022, 0.7, (1.7725, 49.6)),
    (2.4883, 1.08, None),
    (17.0253, 2.57, (1.92286, 20.88)),  # 5
    (-17.0253, 0.59, None),
    (6.847, 1.14, (1.92286, 20.88)),
    (3.3467, 0.11, None),
    (4.0003, 2.83, (1.66739, 51.47)),
    (-4.0003, 0.1, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (5.0756, 2.41, (1.497, 81.54)),
    (-5.0756, 0.17, None),
    (-3.613, 0.8, (1.95906, 17.47)),
    (-6.3912, 1.3, None),  # 15
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 0.62, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, 1.618167e-02, -6.990582e-03, 1.002364e-02, -7.285379e-03, 2.267006e-03, -1.055025e-04, -2.401201e-05, -4.225094e-05, 1.378468e-05, 6.738161e-08, -7.366189e-08, -1.412619e-07, 3.730547e-08, -1.060881e-08, 3.544318e-09, -5.43118e-10, 2.304405e-11, 8.470596e-13),
    2: (0.0, 2.098076e-02, -6.313129e-03, 9.827392e-03, -1.627143e-02, 1.462165e-02, 6.470903e-03, -1.80791e-02, 8.288594e-03, -6.38562e-04, 1.689505e-03, -1.711072e-03, 8.36284e-05, 3.211565e-04, -5.588769e-05, -3.361337e-05, 1.20868e-05, -8.495063e-07, -6.07911e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323031B2/example-6")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
