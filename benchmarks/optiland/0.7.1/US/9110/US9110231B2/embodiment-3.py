"""US9110231B2/embodiment-3: camera lens, 12 elements, 1 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 1.46
HALF_FIELD = 43.6782

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.056, 0.0687, (1.58913, 61.3)),  # 1
    (0.7369, 0.6922, None),
    (-1.6976, 0.0516, (1.64769, 33.8)),
    (6.0142, 0.2088, (2.001, 29.1)),
    (-1.4828, 0.0198, None),  # 5
    (-1.3085, 0.0516, (1.59551, 39.2)),
    (6.582, 0.0043, None),
    (1.3845, 0.3124, (1.83481, 42.7)),
    (-1.2822, 0.043, (1.75211, 25)),
    (0.9947, 0.2127, (2.001, 29.1)),  # 10
    (50.1627, 0.1222, None),
    (INF, 0.0859, None),  # 12: stop
    (3.188, 0.0722, (1.83481, 42.7)),
    (140.5228, 0.2835, None),
    (-1.0745, 0.0387, (1.82115, 24.1)),  # 15
    (-3.6069, 0.0243, None),
    (16.2794, 0.275, (1.7725, 49.6)),
    (-0.7267, 0.0429, None),
    (-1.2452, 0.4444, (1.84666, 23.8)),
    (-1.4448, 0.1151, None),  # 20
    (-1.6369, 0.043, (1.82115, 24.1)),
    (-6.145, 0.481829, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -8.91809e-01, 1.27191e+00, -3.32429e+01, 1.80817e+02, -5.18316e+02),
    21: (0.0, -1.60275e+00, 6.36984e+00, -2.08901e+01, 3.46768e+01, -2.69215e+01),
    22: (0.0, -1.44294e+00, 5.52201e+00, -1.57181e+01, 2.30984e+01, -1.41666e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110231B2/embodiment-3")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
