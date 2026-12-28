"""US12474551B2/example-2: camera lens, 11 elements, 29.21 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 29.21 / 2.9
HALF_FIELD = 24.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.20363, 1.0, (1.51633, 64.06)),  # 1
    (8.84043, 2.195, None),
    (76.50126, 0.82, (1.62041, 60.29)),
    (17.94823, 2.376, (1.7552, 27.53)),
    (-363.8454, 2.0, None),  # 5
    (INF, 5.947, None),  # 6: stop
    (94.45673, 4.116, (1.497, 81.54)),
    (-13.94981, 1.813, None),
    (-11.84105, 1.001, (1.71736, 29.5)),
    (30.49914, 4.542, (1.53775, 74.7)),  # 10
    (-18.07418, 0.514, None),
    (35.38398, 4.997, (1.67686, 54.8)),
    (-15.89755, 2.0, None),
    (-336.40992, 2.137, (1.98613, 16.48)),
    (-35.56214, 0.529, None),  # 15
    (-39.65745, 1.804, (1.51633, 64.14)),
    (-25.44229, 0.85, (1.90043, 37.37)),
    (16.25033, 11.103, None),
    (249.88692, 4.002, (1.58313, 59.38)),
    (-46.26702, 15.446, None),  # 20
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.084, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 1.4788034e-04, 0.0, -5.5884692e-06, 0.0, 1.432432e-07, 0.0, -2.4642472e-09, 0.0, 2.1130333e-11, 0.0, -5.5493747e-15, 0.0, -7.8781433e-16, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 1.079783e-04, 0.0, -5.2823446e-06, 0.0, 3.5459254e-08, 0.0, 2.5556827e-09, 0.0, -1.3952316e-10, 0.0, 2.8366966e-12, 0.0, -2.2421138e-14, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -2.4949955e-05, 0.0, 1.5179484e-07, 0.0, -1.5602022e-09, 0.0, -9.5020633e-11, 0.0, 2.9332264e-12, 0.0, -3.2086009e-14, 0.0, 1.1693595e-16, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 4.4783325e-05, 0.0, 1.5374227e-07, 0.0, -4.5184911e-09, 0.0, 3.9887922e-11, 0.0, 2.6545658e-13, 0.0, -6.2628824e-15, 0.0, 2.0410709e-17, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 1.3694908e-05, 2.8271635e-07, -4.4295197e-08, 2.0878762e-09, 1.0686059e-10, -7.9030083e-12, -7.5046195e-13, 3.994896e-14, -3.3936653e-15, 3.568642e-17, 3.7528079e-17, -6.3644724e-18, 4.3606782e-20, 1.3240476e-20, 2.8268675e-21, 3.2062063e-23, -9.4954975e-25),
    20: (0.0, 1.7439327e-05, -3.3960117e-07, 8.2788177e-09, 4.6960385e-09, -4.4123357e-10, -2.8559426e-12, -4.1356693e-13, 8.774373e-15, 5.9267939e-16, -1.0246854e-16, 3.9021976e-17, 1.7136237e-18, -3.5264233e-19, -1.5258323e-20, -6.5241468e-22, 2.2996167e-22, 6.0848408e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12474551B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
