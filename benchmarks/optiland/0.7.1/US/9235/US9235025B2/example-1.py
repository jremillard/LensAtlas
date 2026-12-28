"""US9235025B2/example-1: camera lens, 10 elements, 49.53 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 49.53 / 1.45
HALF_FIELD = 23.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.471, 5.22, (1.854, 40.4)),  # 1
    (-169.176, 1.55, None),
    (-78.868, 1.3, (1.80809, 22.8)),
    (131.78, 0.2, None),
    (85.204, 4.9, (1.883, 40.8)),  # 5
    (-88.169, 0.48, None),
    (294.021, 3.04, (1.80809, 22.8)),
    (-69.834, 1.6, (1.7725, 49.6)),
    (32.32, 11.19, None),
    (INF, 0.7, None),  # 10: stop
    (51.567, 5.49, (1.804, 46.6)),
    (-30.6, 1.2, (1.65412, 39.7)),
    (30.799, 7.37, None),
    (-16.352, 1.5, (1.85478, 24.8)),
    (70.692, 7.43, (1.883, 40.8)),  # 15
    (-28.636, 0.15, None),
    (153.506, 8.05, (1.854, 40.4)),
    (-33.829, 38.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.89259e-06, -7.63221e-10, -2.2325e-13, 2.49921e-15, 0.0),
    9: (0.0, 8.69296e-07, 1.56418e-08, -1.51039e-10, 7.43393e-13, -1.49889e-15),
    18: (0.0, 4.17822e-06, 2.03663e-09, 1.86499e-13, 8.53744e-16, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235025B2/example-1")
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
