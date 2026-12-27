"""US9323031B2/example-7: wide-angle lens, 7 elements, 2.2 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 2.2 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.5325, 1.32, (1.7433, 49.33)),  # 1
    (4.0192, 1.34, None),
    (10.194, 1.0, (1.7432, 49.34)),
    (2.6618, 1.08, None),
    (20.8193, 2.99, (1.92286, 20.88)),  # 5
    (-20.8193, 0.28, None),
    (5.2331, 1.08, (1.7552, 27.51)),
    (3.1768, 0.24, None),
    (4.1136, 3.18, (1.58913, 61.14)),
    (-4.1136, 0.16, None),  # 10
    (INF, 1.05, None),  # 11: stop
    (4.7847, 2.44, (1.497, 81.54)),
    (-4.7847, 0.15, None),
    (-3.4471, 1.31, (1.95906, 17.47)),
    (-6.5834, 0.49, None),  # 15
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.62, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, 1.54732e-02, -1.881666e-02, 1.340662e-02, -8.804507e-04, -1.963644e-03, 2.325839e-04, 2.377615e-04, -3.281721e-05, -1.913305e-05, 2.636222e-06, 1.064677e-06, -1.538042e-07, -2.980324e-08, 2.409849e-09, 1.327585e-09, -2.048514e-10, 6.940348e-12, 9.328899e-14),
    2: (0.0, 1.35393e-02, 1.61317e-02, -7.068295e-02, 8.497499e-02, -3.533114e-02, 3.501855e-03, -3.339186e-03, 1.732856e-03, 1.386413e-03, -4.565792e-04, -3.682245e-04, 9.553801e-05, 4.0038e-05, -1.772752e-06, -6.335444e-06, 3.361039e-07, 4.519371e-07, -6.787867e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323031B2/example-7")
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
