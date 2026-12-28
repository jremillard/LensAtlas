"""US12411318B2/table-13: camera lens, 7 elements, 14 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 14 / 3.1
HALF_FIELD = 16.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 3.2, (1.6349, 23.9)),  # 1
    (INF, 3.2, (1.6349, 23.9)),
    (INF, 1.4598, None),
    (13.29356, 2.4, (1.66, 20.4)),
    (55.35429, 1.4, None),  # 5
    (86.54097, 1.0, (1.5676, 37.3)),
    (4.62921, 0.0, None),
    (INF, 4.99573, None),  # 8: stop
    (5.09364, 2.2283, (1.5441, 56)),
    (-9.581, 0.25, None),  # 10
    (-14.1695, 1.2, (1.615, 25.9)),
    (10.17742, 0.2726, None),
    (8.01012, 1.2, (1.5441, 56)),
    (-68.14193, 4.21427, None),
    (-11.48048, 3.38, (1.6714, 19.2)),  # 15
    (-6.76743, 0.42, None),
    (-25.92795, 0.673, (1.5441, 56)),
    (7.39724, 3.0, None),
    (INF, 0.11, (1.5167, 64.1)),
    (INF, 0.8062, None),  # 20
    (INF, 0.2398, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-17.57401954, 1.664826e-03, -5.81e-05, 3.04e-07, 1.96e-06, -5.66e-07, 8.14e-08, -6.6e-09, 2.87e-10, -5.24e-12),
    5: (-99.0, 1.577863e-03, -2.08991e-04, 5.64e-05, -9.6e-06, 9.72e-10, 2.91e-07, -5.19e-08, 3.98e-09, -1.18e-10),
    6: (0.0, -6.970916e-03, -1.2e-06, 3.7904e-04, -1.72e-04, 4.49e-05, -7.55e-06, 8e-07, -4.81e-08, 1.25e-09),
    7: (0.0, -1.0342467e-02, 4.63001e-04, 3.02e-04, -1.73627e-04, 5.11e-05, -9.4e-06, 1.07e-06, -6.94e-08, 1.94e-09),
    9: (0.0, -2.33794e-04, -3.36e-05, 5.82e-05, -3.45e-05, 1.06e-05, -1.82e-06, 1.8e-07, -9.49e-09, 2.06e-10),
    10: (0.0, -5.979013e-03, 7.667736e-03, -4.33e-03, 1.473972e-03, -3.2e-04, 4.48e-05, -3.88e-06, 1.88e-07, -3.89e-09),
    11: (0.0, -1.2750259e-02, 1.3729473e-02, -8.188159e-03, 3.01475e-03, -7.15998e-04, 1.1e-04, -1.04e-05, 5.54e-07, -1.26e-08),
    12: (0.0, -1.8939665e-02, 2.2025044e-02, -1.4370142e-02, 5.858933e-03, -1.541652e-03, 2.60413e-04, -2.71e-05, 1.57e-06, -3.87e-08),
    13: (0.0, -1.3292598e-02, 1.8002103e-02, -1.1696733e-02, 4.701092e-03, -1.208219e-03, 1.98292e-04, -2e-05, 1.11e-06, -2.64e-08),
    14: (0.0, 1.349832e-03, 1.910194e-03, -1.123441e-03, 3.55935e-04, -4.21e-05, -6.06e-06, 2.62e-06, -3.14e-07, 1.32e-08),
    15: (0.0, 9.2278e-04, -4.86473e-04, 2.35583e-04, -1.07237e-04, 3.09e-05, -5.57e-06, 6.05e-07, -3.65e-08, 9.34e-10),
    16: (0.0, -2.369001e-03, 6.45723e-04, 6.01e-05, -7.27e-05, 1.91e-05, -2.64e-06, 2.09e-07, -8.84e-09, 1.54e-10),
    17: (0.0, -2.9414593e-02, 6.666487e-03, -7.99631e-04, -3.15e-05, 3.11e-05, -5.58e-06, 5.11e-07, -2.44e-08, 4.8e-10),
    18: (0.0, -2.7210132e-02, 7.181495e-03, -1.617686e-03, 2.97276e-04, -4.21e-05, 4.35e-06, -3.04e-07, 1.27e-08, -2.39e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411318B2/table-13")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
