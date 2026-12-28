"""US9465202B2/example-1: camera lens, 10 elements, 14.47 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 14.47 / 2.88
HALF_FIELD = 44.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.47, 1.28, (1.57135, 53)),  # 1
    (13.366, 5.87, None),
    (34.115, 2.5, (1.58312, 59.4)),
    (8.652, 4.36, None),
    (19.242, 9.35, (1.88299, 40.8)),  # 5
    (-15.365, 1.04, (1.5927, 35.3)),
    (65.976, 3.5, None),
    (INF, 4.0, None),  # 8: stop
    (-135.66, 0.81, (1.54072, 47.2)),
    (10.267, 3.56, (1.497, 81.5)),  # 10
    (310.98, 0.15, None),
    (16.67, 4.58, (1.59522, 67.7)),
    (-38.648, 3.48, None),
    (-31.646, 3.99, (1.58312, 59.4)),
    (-14.923, 0.15, None),  # 15
    (-24.453, 1.05, (1.673, 38.1)),
    (21.331, 8.08, (1.497, 81.5)),
    (-21.331, 11.46, None),
    (INF, 2.8, (1.5168, 64.2)),
    (INF, -0.000536, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 1.0465349e-03, -1.4397107e-03, 1.0398983e-03, -3.1920537e-04, 9.8764948e-06, 2.0049033e-05, -4.523444e-06, -1.2044515e-07, 1.6644987e-07, -1.5441504e-08, -2.0089199e-09, 4.2314856e-10, -4.4798993e-12, -4.0229593e-12, 2.6771169e-13, 8.864113e-15, -1.468078e-15, 4.1786408e-17),
    4: (-1.0, -2.0064589e-04, 8.7627361e-04, -4.6280566e-04, 5.4357538e-05, 5.3965805e-05, -1.8881007e-05, -1.2980213e-06, 1.4300798e-06, -9.878293e-08, -4.7407088e-08, 6.8759162e-09, 6.8689587e-10, -1.7107481e-10, -1.262354e-12, 1.9335761e-12, -6.5410638e-14, -8.3761467e-15, 4.7807633e-16),
    14: (-1.0, 6.6209788e-04, -3.0527109e-04, -3.7260454e-04, 5.0663981e-04, -2.4264898e-04, 3.8450732e-05, 9.5922739e-06, -4.7789385e-06, 4.4093736e-07, 1.0955244e-07, -2.6889472e-08, 5.1554995e-10, 4.1805549e-10, -4.3160704e-11, -6.5726519e-13, 3.3491667e-13, -1.8401488e-14, 2.8240933e-16),
    15: (-1.0, 1.8582591e-03, -2.258189e-03, 1.3297504e-03, -2.6424215e-04, -5.0654566e-05, 2.8177517e-05, -8.5212341e-07, -1.1794696e-06, 1.0703228e-07, 3.2734368e-08, -4.4313123e-09, -5.5463438e-10, 1.0524468e-10, 4.0137487e-12, -1.3923536e-12, 2.3442922e-14, 7.1987544e-15, -3.4821496e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9465202B2/example-1")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
