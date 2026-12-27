"""US11442245B2/example-4: camera lens, 9 elements, 44.2 mm, f/3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 44.2 / 3.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.161, 0.76, (1.6727, 32.1)),  # 1
    (15.601, 2.3, (1.804, 46.58)),
    (48.72, 5.37, None),
    (INF, 4.82, None),  # 4: stop
    (-46.768, 0.81, (1.60342, 38.03)),  # 5
    (17.896, 3.55, (1.8515, 40.78)),
    (-37.62, 1.3, None),
    (-15.846, 0.76, (1.54814, 45.78)),
    (24.793, 5.68, (1.6516, 58.55)),
    (-19.444, 4.34, None),  # 10
    (-25.527, 1.25, (1.774, 49.6)),
    (-26.54, 4.47, None),
    (-17.751, 2.76, (1.80518, 25.42)),
    (-95.649, 1.56, None),
    (954.163, 5.21, (1.963, 24.11)),  # 15
    (-56.789, 11.07, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.06592, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, 7.1817193e-05, -6.4461023e-06, 7.1033849e-07, 3.1399725e-08, -4.9142794e-09, -3.5189268e-10, -1.3719128e-11, 2.304711e-12, 1.9463475e-13, 2.3660184e-15, -7.9887108e-16, 6.1511353e-17, -1.5291807e-17, -2.4944063e-18, 4.2520378e-19, -5.6960778e-21, -6.9631398e-22),
    12: (0.0, 1.1128434e-04, -1.5144397e-05, 1.9132423e-06, -3.5732597e-10, -7.5444206e-09, -4.4101884e-10, 9.1082269e-12, 2.3076457e-12, 2.3329482e-13, 6.7500117e-15, -7.9799225e-16, -1.598617e-16, -5.9709336e-18, -1.4867271e-20, -2.5583406e-20, 2.6038303e-20, -1.4406905e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11442245B2/example-4")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
