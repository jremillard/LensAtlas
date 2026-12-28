"""US12443007B2/example-3: wide-angle lens, 11 elements, 9.273 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 9.273 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.04646, 1.0, (1.883, 40.76)),  # 1
    (13.15783, 2.559, None),
    (31.83904, 2.0, (1.58313, 59.38)),
    (9.97237, 4.962, None),
    (31.76571, 1.0, (1.497, 81.54)),  # 5
    (9.75554, 5.843, None),
    (-21.62845, 1.543, (1.68948, 31.02)),
    (-17.14356, 1.5, None),
    (34.59414, 4.629, (1.51742, 52.43)),
    (12.27041, 5.097, (1.48749, 70.24)),  # 10
    (-14.42203, 1.572, None),
    (INF, 8.937, None),  # 12: stop
    (32.89857, 2.0, (1.883, 40.76)),
    (10.86005, 2.43, (1.66382, 27.35)),
    (30.83061, 0.1, None),  # 15
    (15.92646, 3.813, (1.4971, 81.56)),
    (-33.90404, 0.1, None),
    (28.30507, 1.0, (1.92119, 23.96)),
    (10.20984, 5.68, (1.497, 81.54)),
    (-47.22514, 11.906, None),  # 20
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 2.386, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    3: (0.0, 2.9903819e-04, -1.4083778e-05, -1.2770152e-06, 7.1766822e-08, 6.9802344e-09, -6.2210845e-11, -3.674186e-11, 8.4409839e-13, 3.8980255e-14),
    4: (0.0, 2.893905e-04, -3.121056e-06, -3.1473533e-06, 2.918794e-07, -1.636254e-08, 7.4726634e-10, 7.6230249e-11, -1.3385784e-11, 1.9798736e-12),
    7: (0.0, -1.8614883e-04, 0.0, 1.3493076e-06, 0.0, 7.1095847e-09, 0.0, -2.6240897e-10, 0.0, 0.0),
    8: (0.0, -1.2821806e-04, 0.0, 1.3201336e-06, 0.0, -3.2913636e-09, 0.0, -1.3177004e-10, 0.0, 0.0),
    16: (0.0, 2.5425175e-05, 0.0, -1.4845341e-07, 0.0, 2.4701372e-09, 0.0, -3.5731229e-11, 0.0, 0.0),
    17: (0.0, 6.6694127e-05, 0.0, -1.7974378e-07, 0.0, 7.2336736e-10, 0.0, -3.5616886e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12443007B2/example-3")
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
