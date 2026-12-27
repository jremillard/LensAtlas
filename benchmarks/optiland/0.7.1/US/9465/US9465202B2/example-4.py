"""US9465202B2/example-4: wide-angle lens, 11 elements, 12.37 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 12.37 / 2.88
HALF_FIELD = 49.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.408, 2.2, (1.58913, 61.3)),  # 1
    (17.011, 3.22, None),
    (26.595, 2.5, (1.60311, 60.7)),
    (12.683, 7.25, None),
    (75.86, 2.65, (1.58313, 59.5)),  # 5
    (10.509, 3.0, None),
    (18.638, 8.3, (1.88299, 40.8)),
    (-13.211, 2.71, (1.5927, 35.3)),
    (44.449, 2.6, None),
    (INF, 3.71, None),  # 10: stop
    (67.064, 1.16, (1.53172, 48.9)),
    (10.006, 3.7, (1.497, 81.5)),
    (37.905, 0.3, None),
    (19.245, 7.5, (1.59522, 67.7)),
    (-16.787, 0.65, None),  # 15
    (-31.713, 4.3, (1.58313, 59.5)),
    (-14.914, 0.25, None),
    (-18.627, 1.1, (1.673, 38.1)),
    (21.196, 7.01, (1.497, 81.5)),
    (-21.196, 12.19, None),  # 20
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 0.002726, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    5: (-1.01028572, 4.172808e-03, -2.983095e-03, 1.471427e-03, -3.74691e-04, 3.83127e-05, 3.27221e-06, -9.7991e-07, -3.45608e-08, 2.20764e-08, -4.80817e-10, -1.81283e-10, -1.62678e-11, 5.04739e-12, -1.24284e-13, -2.49737e-14, 5.96186e-16, 1.23311e-16, -5.56254e-18),
    6: (-0.85956464, 2.879219e-03, -1.872856e-03, 9.58133e-04, -2.2139e-04, 2.31617e-05, -2.19184e-06, 1.19201e-06, -3.38639e-07, 2.98476e-08, 2.40664e-09, -4.49211e-10, -1.64421e-12, -2.11155e-12, 5.16483e-13, 1.38428e-13, -3.34365e-14, 2.36129e-15, -5.45164e-17),
    16: (-0.998975969, 2.670399e-03, -3.542972e-03, 2.32539e-03, -8.5342e-04, 1.62868e-04, -1.3994e-05, 9.51478e-07, -3.2431e-07, 3.76937e-08, 3.97889e-09, -8.9748e-10, 7.91018e-11, -1.49371e-11, 1.10275e-12, 8.63807e-14, 8.49054e-16, -2.19874e-15, 1.25397e-16),
    17: (-1.30740881, 2.760211e-03, -2.134844e-03, 8.89157e-04, -2.18615e-04, 4.40523e-05, -1.27967e-05, 3.58356e-06, -6.09277e-07, 5.99402e-08, -5.22003e-09, 7.24533e-10, -7.83095e-11, 6.04584e-12, -9.60957e-13, 1.42732e-13, -9.8466e-15, 2.31585e-16, 1.32029e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9465202B2/example-4")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
