"""US12468118B2/example-3: wide-angle lens, 13 elements, 9.315 mm, f/1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 9.315 / 1.77
HALF_FIELD = 49.7611

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.9059, 1.2, (1.95375, 32.3)),  # 1
    (10.541, 2.9672, None),
    (12.4907, 2.5, (1.51602, 56.5)),
    (7.2859, 11.9012, None),
    (-14.8729, 0.8, (1.497, 81.6)),  # 5
    (73.9155, 0.01, (1.56732, 42.8)),
    (73.9155, 2.345, (2.001, 29.1)),
    (-18.5301, 2.2766, None),
    (-12.0144, 1.0, (1.497, 81.6)),
    (-17.341, 1.0, None),  # 10
    (INF, 4.3287, None),  # 11: stop
    (15.2834, 4.083, (1.53775, 74.7)),
    (-42.6242, 0.5172, None),
    (INF, 0.8, (1.95375, 32.3)),
    (13.2362, 0.01, (1.56732, 42.8)),  # 15
    (13.2362, 3.6765, (1.497, 81.6)),
    (-24.731, 0.9349, None),
    (106.1389, 4.0438, (1.51602, 56.5)),
    (-19.8065, 1.2, None),
    (-11.1191, 2.2681, (1.6419, 22.5)),  # 20
    (-21.6942, 3.4597, None),
    (30.8359, 3.6781, (1.48749, 70.4)),
    (-42.5934, 10.8022, None),
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.270512, 8.23955e-05, -1.41872e-06, 1.25669e-08, -6.48285e-11),
    4: (-0.998814, 1.52609e-04, -2.63666e-06, 7.17647e-09, -1.52969e-10),
    18: (0.0, -2.28763e-04, -4.54975e-06, 1.65888e-08, -4.77889e-10),
    19: (0.0, -8.38116e-05, -5.31109e-06, 5.08478e-08, -3.19373e-10),
    20: (0.0, 1.0264e-03, -1.11239e-05, 8.24437e-08, -1.66997e-10),
    21: (0.0, 7.73439e-04, -4.36622e-06, -1.82425e-08, 2.651e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12468118B2/example-3")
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
