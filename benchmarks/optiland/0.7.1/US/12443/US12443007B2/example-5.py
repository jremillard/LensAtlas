"""US12443007B2/example-5: wide-angle lens, 11 elements, 8.258 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 8.258 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.31916, 1.0, (1.64, 60.08)),  # 1
    (13.15783, 2.052, None),
    (20.75402, 1.979, (1.58313, 59.38)),
    (11.80042, 3.84, None),
    (22.89017, 2.604, (1.51633, 64.14)),  # 5
    (8.09476, 5.29, None),
    (36.50812, 1.853, (1.92286, 20.88)),
    (-694.34539, 1.5, None),
    (50.65064, 4.565, (1.68893, 31.07)),
    (14.45227, 1.437, (1.72, 50.23)),  # 10
    (588.82703, 1.0, None),
    (INF, 4.177, None),  # 12: stop
    (40.06327, 1.0, (1.91082, 35.25)),
    (10.18776, 2.87, (1.7495, 35.33)),
    (63.15611, 0.12, None),  # 15
    (16.64989, 5.593, (1.4971, 81.56)),
    (-12.00913, 0.099, None),
    (40.1308, 1.0, (1.91082, 35.25)),
    (10.79424, 5.97, (1.497, 81.61)),
    (-32.50688, 11.257, None),  # 20
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 2.398, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    3: (0.0, 5.1372622e-04, -2.1987709e-05, -3.5149683e-06, 3.2842222e-07, 1.980437e-09, -4.213003e-10, -5.6821937e-11, 1.2523848e-12, 3.1670693e-13),
    4: (0.0, 4.3307992e-04, -2.614062e-05, -2.5707968e-06, -5.9874839e-08, -9.4112008e-09, 1.4146572e-09, 2.5165761e-10, -5.8060325e-12, -1.2104376e-12),
    7: (0.0, -2.3570092e-04, 0.0, 2.2029764e-06, 0.0, 2.7373538e-08, 0.0, -7.1060563e-10, 0.0, 0.0),
    8: (0.0, -2.2337396e-04, 0.0, 3.7905745e-06, 0.0, -2.8561801e-08, 0.0, -3.1083669e-10, 0.0, 0.0),
    16: (0.0, -4.0234476e-05, 0.0, 4.457684e-07, 0.0, -4.0795207e-09, 0.0, -1.675506e-11, 0.0, 0.0),
    17: (0.0, 1.7409058e-04, 0.0, -1.0539836e-08, 0.0, 7.0017939e-09, 0.0, -9.2826642e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12443007B2/example-5")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
