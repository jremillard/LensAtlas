"""US11675161B2/embodiment-3: telephoto lens, 5 elements, 30 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 30 / 3
HALF_FIELD = 5.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (8.541, 4.6, (1.544, 56.04)),
    (28.992, 4.5, None),
    (42.568, 2.6, (1.5233, 54.52)),
    (-5.185, 0.0, None),  # 5
    (-5.185, 2.363, (1.6614, 20.41)),
    (-18.373, 0.75, None),
    (-18.019, 2.62, (1.5345, 57.09)),
    (5.88, 3.0, None),
    (9.203, 2.65, (1.6614, 20.41)),  # 10
    (38.987, 6.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.26548, 7.3301e-05, 1.1891e-06, 7.1539e-08, -7.9572e-10, 8.4492e-12, 1.3235e-12, 3.754e-15, -1.4694e-15, 2.9984e-17),
    3: (32.421, -8.4568e-05, 1.3954e-06, -4.4457e-08, 4.5658e-09, -6.0081e-11, -1.8986e-11, -1.2596e-14, 6.6827e-14, -2.2921e-15),
    4: (-199.99, -2.2478e-04, -1.0526e-05, 1.9293e-06, -7.1067e-08, -2.4108e-09, 3.9814e-11, 7.4187e-12, 6.7467e-13, -3.4875e-14),
    5: (-0.099543, 2.4252e-03, -1.0743e-04, 1.676e-06, 5.5172e-07, -4.3693e-09, -1.3063e-09, -9.3112e-11, 1.6741e-12, 2.6123e-13),
    6: (-0.099543, 2.4252e-03, -1.0743e-04, 1.676e-06, 5.5172e-07, -4.3693e-09, -1.3063e-09, -9.3112e-11, 1.6741e-12, 2.6123e-13),
    7: (-5.6285, 5.0647e-04, -2.9629e-05, 2.638e-06, -1.6447e-08, 3.4223e-09, -6.2468e-10, 8.9699e-13, -2.8814e-12, 2.918e-13),
    8: (-43.35, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-0.68705, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-2.5933, -2.8722e-04, -1.2526e-05, 3.7596e-06, -4.7981e-07, 2.3049e-08, 1.0072e-09, -9.4856e-11, -4.9857e-12, 3.5674e-13),
    11: (-196.02, -2.9638e-04, -1.9819e-05, -1.939e-06, 5.9539e-07, -4.916e-08, -9.2062e-10, 3.9352e-10, -2.1141e-11, 2.3239e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11675161B2/embodiment-3")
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
