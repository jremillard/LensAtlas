"""US12782697B2/example-5: camera lens, 25 elements, 10 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 10 / 2.1
HALF_FIELD = 28.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (-359.395, 2.5, (1.757, 47.8)),  # 1
    (396.597, 3.49, None),
    (3117.014, 2.5, (1.801, 35)),
    (428.503, 10.31, (1.53775, 74.7)),
    (-298.825, 0.2, None),  # 5
    (308.225, 11.09, (1.43387, 95.1)),
    (-319.836, 9.01, None),
    (206.781, 7.07, (1.43387, 95.1)),
    (902.408, 0.2, None),
    (165.759, 8.02, (1.43387, 95.1)),  # 10
    (654.064, 0.2, None),
    (127.264, 8.35, (1.43875, 94.7)),
    (366.196, 0.48, None),
    (145.267, 1.0, (1.883, 40.8)),
    (20.067, 8.39, None),  # 15
    (-71.498, 0.9, (1.816, 46.6)),
    (143.171, 0.7, None),
    (64.307, 6.39, (1.8081, 22.8)),
    (-50.81, 4.06, None),
    (-58.234, 1.5, (1.816, 46.6)),  # 20
    (INF, 123.36, None),
    (-45.236, 1.3, (1.72916, 54.7)),
    (72.15, 3.8, (1.84666, 23.8)),
    (21853.295, 14.95, None),
    (-222.662, 4.63, (1.60738, 56.8)),  # 25
    (-52.201, 0.15, None),
    (163.221, 4.62, (1.51823, 58.9)),
    (-121.111, 5.61, None),
    (INF, 1.0, None),  # 29: stop
    (40.232, 8.83, (1.48749, 70.2)),  # 30
    (-88.682, 1.5, (1.801, 35)),
    (337.95, 0.15, None),
    (24.493, 7.82, (1.48749, 70.2)),
    (147.581, 1.5, (1.883, 40.8)),
    (22.564, 39.7, None),  # 35
    (507.251, 5.75, (1.57501, 41.5)),
    (-36.972, 0.2, None),
    (113.617, 1.2, (1.816, 46.6)),
    (19.51, 8.03, (1.51742, 52.4)),
    (-94.0, 0.2, None),  # 40
    (26.835, 5.65, (1.497, 81.5)),
    (-141.83, 1.2, (1.883, 40.8)),
    (32.898, 1.0, None),
    (19.848, 2.86, (1.51742, 52.4)),
    (34.69, 3.8, None),  # 45
    (INF, 33.0, (1.60859, 46.4)),
    (INF, 13.2, (1.5168, 64.2)),
    (INF, 8.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    21: (-6773710000000000.0, -3.77917e-06, -3.26883e-09, -1.3112e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12782697B2/example-5")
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
