"""US10809494B2/example-1: miniature camera lens, 5 elements, 5.68 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.68 / 2.21
HALF_FIELD = 21.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.7967, None),  # 1: stop
    (1.4102, 1.0512, (1.544, 55.86)),
    (-57.4281, 0.2587, None),
    (-4.0986, 0.23, (1.661, 20.37)),
    (4.2034, 0.2376, None),  # 5
    (5.8539, 0.27, (1.661, 20.37)),
    (6.5491, 1.0994, None),
    (-3.5, 0.325, (1.544, 55.86)),
    (-196.4474, 0.1085, None),
    (-94.9642, 0.7195, (1.661, 20.37)),  # 10
    (-8.261, 0.1, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.6406, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.407693e-03, -5.474699e-03, 1.157969e-02, -1.021762e-02, 3.067366e-03, 0.0, 0.0),
    3: (0.0, 8.992907e-02, -3.751727e-02, -1.783428e-02, 3.702434e-02, -1.337892e-02, 0.0, 0.0),
    4: (0.0, 3.109713e-01, -4.340164e-01, 4.098591e-01, -2.34635e-01, 2.750061e-01, -3.060518e-01, 1.200984e-01),
    5: (0.0, 2.229563e-01, -9.051976e-01, 4.865945e+00, -1.915265e+01, 4.445913e+01, -5.293288e+01, 2.560609e+01),
    6: (0.0, -1.633799e-01, -4.141071e-01, 3.028476e+00, -1.15169e+01, 2.479507e+01, -2.749487e+01, 1.237204e+01),
    7: (0.0, -5.007662e-02, 4.421675e-05, 4.734433e-01, -1.395972e+00, 2.639468e+00, -2.568046e+00, 7e-01),
    8: (0.0, 1.582924e-02, -1.193175e-01, 1.467223e-01, -7.789333e-02, 2.200698e-02, -3.175992e-03, 1.818016e-04),
    9: (0.0, 1.243904e-01, -2.014576e-01, 1.218527e-01, -3.691744e-02, 7.063018e-03, -8.917531e-04, 7.673108e-05),
    10: (0.0, 5.814651e-02, -4.068109e-02, -2.028018e-02, 2.920151e-02, -1.174178e-02, 2.094079e-03, -1.419559e-04),
    11: (0.0, -4.340858e-02, 2.026847e-02, -6.462364e-03, -1.96131e-03, 1.919025e-03, -4.487499e-04, 3.52936e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10809494B2/example-1")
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
