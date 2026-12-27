"""US12601898B2/example-4: telephoto lens, 14 elements, 145.66 mm, f/8.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 145.66 / 8.25
HALF_FIELD = 9.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.8206, 1.4997, (1.91082, 35.25)),  # 1
    (122.265, 0.1003, None),
    (19.8823, 3.7466, (1.497, 81.54)),
    (162.3934, 1.3658, None),
    (-49.3926, 1.5003, (1.79637, 47.2)),  # 5
    (155.6484, 2.046, (1.56506, 42.8)),
    (-39.5378, 0.1002, None),
    (40.0763, 1.9664, (1.91082, 35.25)),
    (13.2902, 3.1124, (1.497, 81.54)),
    (109.5285, 1.4995, None),  # 10
    (INF, 1.5001, None),  # 11: stop
    (26.3386, 4.9422, (1.53325, 54.58)),
    (91.4493, 1.0004, (1.75791, 52.21)),
    (19.0967, 11.1792, None),
    (240.7391, 1.9254, (1.83768, 29.52)),  # 15
    (-13.0409, 1.5096, (1.816, 46.55)),
    (26.5756, 1.1175, None),
    (26.0718, 4.1994, (1.59335, 38.66)),
    (-12.9147, 1.5003, (1.62713, 60.11)),
    (35.9459, 1.5005, None),  # 20
    (51.6145, 2.6935, (1.62884, 35.12)),
    (-36.792, 3.3236, None),
    (-22.0356, 1.4004, (1.94595, 17.98)),
    (-70.9972, 33.9835, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 0.084633, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -4.4139451e-06, 4.5096851e-07, -5.470927e-09, 2.6265152e-11),
    22: (0.0, -1.1469551e-05, 3.5960617e-07, -3.6595035e-09, 1.6525355e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12601898B2/example-4")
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


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
