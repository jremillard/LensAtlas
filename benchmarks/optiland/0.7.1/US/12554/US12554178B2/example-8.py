"""US12554178B2/example-8: telephoto lens, 22 elements, 179.93 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 179.93 / 3.6
HALF_FIELD = 6.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (390.101, 7.01, (1.48749, 70.2)),  # 1
    (-109.067, 0.18, None),
    (116.523, 7.52, (1.49652, 81.8)),
    (-96.991, 1.97, (1.90063, 37.4)),
    (831.126, 0.19, None),  # 5
    (106.176, 6.64, (1.74772, 27.7)),
    (-124.914, 1.97, (1.90065, 37.3)),
    (284.827, 6.57, None),
    (56.798, 1.94, (1.82269, 41.3)),
    (43.696, 8.12, None),  # 10
    (INF, 29.94, None),  # 11: stop
    (53.28, 5.18, (1.49657, 81.8)),
    (573.096, 0.2, None),
    (83.347, 1.66, (1.72867, 31.6)),
    (41.846, 4.81, (1.49646, 82)),  # 15
    (-192.971, 3.22, None),
    (-114.979, 1.79, (1.83247, 44.5)),
    (50.915, 2.15, None),
    (-223.379, 3.31, (1.92295, 18.9)),
    (-44.681, 1.83, (1.81604, 46.6)),  # 20
    (127.282, 8.49, None),
    (77.085, 1.94, (1.92304, 18.9)),
    (44.719, 3.4, None),
    (103.431, 5.56, (1.58313, 59.4)),
    (-48.136, 1.9, None),  # 25
    (54.356, 7.37, (1.51182, 79.1)),
    (-52.471, 6.13, None),
    (96.467, 4.64, (1.67561, 37.6)),
    (-81.492, 1.83, None),
    (-452.895, 1.96, (1.75157, 52.4)),  # 30
    (34.783, 3.03, None),
    (-129.503, 1.9, (1.58313, 59.4)),
    (1706.616, 2.0, None),
    (399.529, 1.97, (1.92299, 18.9)),
    (45.522, 5.72, None),  # 35
    (-53.165, 5.21, (1.88389, 20.4)),
    (-25.0, 3.72, (1.72881, 54.7)),
    (-859.778, 2.84, None),
    (41.728, 5.97, (1.50919, 61.2)),
    (491.906, 31.1, None),  # 40
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, 2.25167e-06, -7.24813e-10, 0.0, 0.0),
    33: (0.0, 6.25777e-06, 8.45846e-09, 1.75823e-11, -8.69122e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12554178B2/example-8")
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
