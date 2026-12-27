"""US10754125B2/example-4: wide-angle lens, 5 elements, 2.47 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.47 / 1.8
HALF_FIELD = 52.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (2.6539, 0.4608, (1.544, 55.86)),
    (-500.3507, 0.1044, None),
    (100.0701, 0.4194, (1.535, 55.66)),
    (-2.4843, 0.3152, None),  # 5
    (-0.7912, 0.2001, (1.661, 20.37)),
    (-1.6698, 0.02, None),
    (8.3903, 0.5924, (1.544, 55.86)),
    (-1.4881, 0.02, None),
    (INF, 0.3013, (1.614, 25.58)),  # 10
    (INF, 0.1237, None),
    (0.9144, 0.4126, (1.535, 55.66)),
    (0.629, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.3059, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.63258, -7.511897e-02, 2.31129e-02, -2.749116e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.216251e-01, -8.69854e-02, -6.125782e-01, 7.026358e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.509188e-01, -2.807985e-01, -1.86028e-01, -8.819706e-02, 4.382463e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-7.917237, -1.500892e-01, 1.134042e-02, -3.609841e-01, -4.003738e-01, 2.116837e+00, -2.613524e+00, 1.066649e+00, 0.0, 0.0),
    6: (-1.045405, 7.15328e-02, -7.604364e-01, 3.227366e+00, -6.782123e+00, 7.672297e+00, -4.623159e+00, 1.315324e+00, 0.0, 0.0),
    7: (0.0, -8.012757e-02, -3.783734e-01, 2.37455e+00, -4.806053e+00, 5.003336e+00, -2.710484e+00, 6.119193e-01, 0.0, 0.0),
    8: (40.42719, -4.933426e-01, 1.439113e+00, -2.452508e+00, 2.779103e+00, -2.202493e+00, 1.141336e+00, -3.38297e-01, 4.202373e-02, 0.0),
    9: (-3.636609, -1.337301e-01, 7.387064e-01, -1.708771e+00, 2.303112e+00, -1.886041e+00, 9.077591e-01, -2.354152e-01, 2.562746e-02, 0.0),
    10: (0.0, 9.546355e-01, -1.772673e+00, 1.904511e+00, -1.48884e+00, 9.071041e-01, -4.49501e-01, 1.624357e-01, -3.582932e-02, 3.57861e-03),
    11: (0.0, 1.293156e+00, -2.747973e+00, 3.308634e+00, -2.632469e+00, 1.385081e+00, -4.722948e-01, 9.964229e-02, -1.174936e-02, 5.893388e-04),
    12: (-1.929494, -2.437873e-01, 3.950192e-03, -1.1202e-01, 2.153171e-01, -1.39615e-01, 4.556846e-02, -8.13994e-03, 7.625235e-04, -2.941679e-05),
    13: (-3.388291, -9.762711e-02, -6.599258e-02, 9.399156e-02, -4.434269e-02, 1.109211e-02, -1.582081e-03, 1.226534e-04, -4.218023e-06, 2.268033e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754125B2/example-4")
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
