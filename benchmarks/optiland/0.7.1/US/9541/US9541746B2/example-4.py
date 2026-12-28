"""US9541746B2/example-4: camera lens, 12 elements, 34.52 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 34.52 / 1.45
HALF_FIELD = 32.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (180.257, 2.5, (1.60311, 60.6)),  # 1
    (29.841, 12.15, None),
    (-114.42, 5.37, (1.80809, 22.8)),
    (-45.348, 5.4, None),
    (-29.72, 1.9, (1.84666, 23.9)),  # 5
    (-198.7, 0.2, None),
    (395.858, 6.27, (1.7725, 49.6)),
    (-44.965, 0.2, None),
    (89.406, 7.76, (1.59282, 68.6)),
    (-39.682, 0.99, None),  # 10
    (97.742, 2.92, (1.80809, 22.8)),
    (-306.412, 1.5, (1.7725, 49.6)),
    (37.061, 13.64, None),
    (INF, 0.8, None),  # 14: stop
    (87.658, 5.04, (1.883, 40.8)),  # 15
    (-61.193, 0.2, None),
    (-189.674, 1.3, (1.51742, 52.4)),
    (26.623, 8.08, None),
    (-19.274, 1.5, (1.80809, 22.8)),
    (118.62, 5.76, (1.804, 46.6)),  # 20
    (-34.387, 0.15, None),
    (1953.952, 6.42, (1.854, 40.4)),
    (-30.384, 38.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -6.64404e-06, -3.95749e-09, 2.22647e-11, -5.40424e-14, 3.38934e-17),
    13: (0.0, 1.27812e-06, 4.18855e-09, -3.3897e-11, 1.54483e-13, -2.47188e-16),
    23: (0.0, 4.58651e-06, -3.68361e-09, 2.91151e-11, -6.69207e-14, 6.66843e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541746B2/example-4")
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
