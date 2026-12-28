"""US9417436B2/example-2: camera lens, 14 elements, 35.42 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 35.42 / 1.45
HALF_FIELD = 31.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.56, 3.67, (1.58313, 59.4)),  # 1
    (25.389, 13.24, None),
    (-177.398, 1.93, (1.48749, 70.2)),
    (42.723, 2.83, None),
    (78.61, 6.08, (1.91082, 35.3)),  # 5
    (-126.409, 4.36, None),
    (-45.423, 1.84, (1.53172, 48.8)),
    (97.064, 2.21, None),
    (75.538, 6.05, (1.497, 81.5)),
    (-101.033, 1.2, (1.80518, 25.4)),  # 10
    (588.889, 0.2, None),
    (88.937, 7.1, (1.72916, 54.7)),
    (-58.874, 7.69, None),
    (46.182, 5.32, (1.91082, 35.3)),
    (-4754.766, 0.96, None),  # 15
    (200.189, 4.85, (1.497, 81.5)),
    (-65.143, 1.56, (1.65412, 39.7)),
    (30.864, 5.83, None),
    (INF, 6.96, None),  # 19: stop
    (-21.936, 1.5, (1.80518, 25.4)),  # 20
    (-132.55, 3.2, (1.72916, 54.7)),
    (-81.634, 0.33, None),
    (83.033, 7.37, (1.59522, 67.7)),
    (-33.741, 0.15, None),
    (-139.898, 4.36, (1.854, 40.4)),  # 25
    (-41.017, 38.998267, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.08011e-06, -5.77575e-09, 9.49534e-12, -1.96264e-14, 5.7798e-18),
    25: (0.0, -7.38078e-06, -2.8213e-09, 6.15573e-12, -3.38342e-14, 3.92626e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417436B2/example-2")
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
