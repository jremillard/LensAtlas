"""US9958656B2/example-5: wide-angle lens, 15 elements, 7.14 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 7.14 / 2.88
HALF_FIELD = 57.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.7, 2.7, (1.72916, 54.68)),  # 1
    (20.15, 4.1, None),
    (14.942, 3.0, (1.8061, 40.88)),
    (8.2, 10.91, None),
    (-227.722, 1.15, (1.437, 95.1)),  # 5
    (15.631, 4.26, None),
    (19.849, 2.5, (1.90366, 31.32)),
    (27.152, 13.83, None),
    (29.117, 3.9, (1.59201, 67.02)),
    (210.15, 10.9, None),  # 10
    (INF, 1.3, None),  # 11: stop
    (-35.0, 0.7, (1.90366, 31.32)),
    (737.351, 0.7, None),
    (72.356, 2.58, (1.8081, 22.76)),
    (-21.327, 0.1, None),  # 15
    (-26.277, 0.7, (2.00069, 25.46)),
    (-159.667, 7.52, None),
    (16.485, 3.07, (1.497, 81.61)),
    (85.137, 0.56, None),
    (21.018, 0.88, (1.804, 46.58)),  # 20
    (11.64, 7.6, (1.437, 95.1)),
    (-469.436, 1.64, None),
    (19.119, 5.65, (1.437, 95.1)),
    (-23.719, 0.16, None),
    (-91.441, 0.85, (1.762, 40.1)),  # 25
    (16.671, 4.89, (1.437, 95.1)),
    (-25.734, 1.0, (1.6935, 53.18)),
    (-48.831, 14.64, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.87, -4.22008e-05, 1.06985e-08, 1.45621e-10, -2.92798e-13, 8.89833e-17),
    4: (-0.993, -9.9146e-06, -1.95061e-07, 4.81517e-10, 1.77213e-12, -1.1735e-14),
    9: (0.0, 7.27856e-05, 2.56753e-07, 3.06925e-09, 2.16181e-11, 0.0),
    10: (0.0, 8.86512e-05, 4.4181e-07, 2.62029e-09, 7.10308e-11, 0.0),
    18: (0.0, 1.48528e-05, 1.33867e-07, -4.05494e-09, 8.36545e-11, 0.0),
    19: (0.0, 5.16313e-05, 3.27973e-07, -8.59119e-09, 1.30893e-10, 0.0),
    28: (0.0, 7.70411e-05, 2.71596e-07, 1.75599e-09, -1.87686e-11, 1.80787e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958656B2/example-5")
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
