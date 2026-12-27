"""US9335516B2/example-1: miniature camera lens, 5 elements, 4.007 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.007 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 4.007, None),  # 1
    (INF, -0.24, None),  # 2: stop
    (1.20078, 0.6, (1.544, 55.9)),
    (14.70467, 0.065, None),
    (-11.3648, 0.293, (1.632, 23.4)),  # 5
    (3.48146, 0.28, None),
    (-10.00069, 0.3, (1.632, 23.4)),
    (-6.71454, 0.58, None),
    (-2.21997, 0.423, (1.544, 55.9)),
    (-1.20934, 0.25, None),  # 10
    (-66.71067, 0.497, (1.544, 55.9)),
    (1.44624, 0.3, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.477, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-4.0398205, 2.8123464e-01, -4.472701e-02, -2.0373113e-01, 7.575986e-01, -9.7994474e-01, 5.8829212e-01),
    4: (-11.238544, 3.0173843e-02, -6.0410514e-02, 4.8982837e-01, -6.2076792e-01, -6.6940177e-01, 1.9123917e+00),
    5: (8.9999999, 8.8527938e-02, -2.142495e-01, 1.3345688e+00, -4.0585947e+00, 5.780972e+00, -2.7985604e+00),
    6: (8.999991, 3.9010611e-02, 5.6482622e-01, -2.3096596e+00, 6.1177885e+00, -8.8570822e+00, 5.9275059e+00),
    7: (8.9999998, -1.087011e-01, -5.7704049e-02, 2.1333147e-01, -9.238973e-01, 1.6733475e+00, -1.4260978e+00),
    8: (9.000009, -3.0962616e-02, -2.2876687e-01, 5.758703e-01, -7.6825828e-01, 5.0293816e-01, -1.2175845e-01),
    9: (2.0117596, 3.9554427e-02, -9.34314e-02, -3.1016047e-01, 5.9219638e-01, -3.8753059e-01, 9.8871445e-02),
    10: (-8.2546848, -2.0224009e-01, 2.5122519e-01, -4.983551e-01, 4.5557641e-01, -1.7661549e-01, 2.4680257e-02),
    11: (-20.999997, -1.004043e-01, -3.7213676e-03, 2.7156971e-02, -9.9388075e-03, 1.4893791e-03, -8.4045492e-05),
    12: (-13.363927, -7.4387761e-02, 2.7857575e-02, -8.85334e-03, 1.2848647e-03, -5.5218459e-05, -1.5012385e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335516B2/example-1")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
