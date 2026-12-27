"""US9625689B2/example-4: camera lens, 15 elements, 24.7 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 24.7 / 1.44
HALF_FIELD = 41.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (70.26, 2.4, (1.741, 52.67)),  # 1
    (28.526, 11.93, None),
    (8844.268, 2.1, (1.7725, 49.6)),
    (50.722, 0.2, (1.55389, 38.09)),
    (41.921, 12.5, None),  # 5
    (298.509, 2.27, (1.7552, 27.58)),
    (88.204, 7.5, (1.74397, 44.85)),
    (-82.134, 0.2, None),
    (62.241, 5.5, (1.7725, 49.61)),
    (-737.077, 5.0, None),  # 10
    (-96.957, 1.3, (1.58313, 59.38)),
    (44.004, 3.72, (1.834, 37.16)),
    (128.781, 6.3, None),
    (47.455, 3.03, (1.6968, 55.52)),
    (90.837, 0.2, None),  # 15
    (33.07, 5.62, (1.68692, 55)),
    (-440.765, 0.2, None),
    (66.442, 1.3, (1.6398, 34.56)),
    (23.078, 5.0, None),
    (INF, 8.45, None),  # 20: stop
    (-20.977, 1.3, (1.78472, 25.68)),
    (51.753, 4.09, (1.7725, 49.6)),
    (-48.262, 1.07, None),
    (362.304, 5.96, (1.741, 52.67)),
    (-34.691, 0.2, None),  # 25
    (-49.773, 4.51, (1.7725, 49.61)),
    (-28.781, 31.464394, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.9584, -3.0161e-06, -1.3095e-10, -1.5079e-12),
    23: (-24.2087, -6.2104e-06, 1.0163e-07, -1.8157e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625689B2/example-4")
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
