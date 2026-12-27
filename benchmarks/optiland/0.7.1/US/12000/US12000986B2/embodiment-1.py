"""US12000986B2/embodiment-1: miniature camera lens, 5 elements, 3.866 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.866 / 1.9
HALF_FIELD = 39.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.413, None),  # 1: stop
    (1.425, 0.605, (1.5444, 55.82)),
    (5.557, 0.139, None),
    (-26.455, 0.22, (1.67, 19.39)),
    (6.674, 0.293, None),  # 5
    (11.293, 0.237, (1.661, 20.53)),
    (14.844, 0.556, None),
    (-14.522, 0.755, (1.5444, 55.82)),
    (-1.44, 0.415, None),
    (-6.149, 0.339, (1.5346, 55.69)),  # 10
    (1.557, 0.4, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.451, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.1669, 4.068e-02, 1.485e-01, -7.4332e-01, 2.518e+00, -5.3159e+00, 7.0961e+00, -5.819e+00, 2.6827e+00, -5.3596e-01),
    3: (17.583, -4.364e-02, -7.3622e-02, 9.4508e-01, -4.7429e+00, 1.3801e+01, -2.4298e+01, 2.5449e+01, -1.4612e+01, 3.5355e+00),
    4: (-20.068, -2.5971e-02, 1.1854e-01, 4.0405e-01, -2.6794e+00, 8.3182e+00, -1.5512e+01, 1.7393e+01, -1.0777e+01, 2.8317e+00),
    5: (37.844, -1.6186e-02, 2.1234e-01, -4.2602e-01, 2.2353e+00, -8.7352e+00, 2.0455e+01, -2.776e+01, 2.0312e+01, -6.1528e+00),
    6: (32.294, -2.3933e-01, 3.1825e-01, -2.9004e+00, 1.485e+01, -4.7082e+01, 9.26e+01, -1.1041e+02, 7.3152e+01, -2.0643e+01),
    7: (-99.0, -1.6863e-01, 5.1854e-02, -4.3397e-01, 1.6884e+00, -4.0403e+00, 6.0074e+00, -5.3844e+00, 2.6788e+00, -5.6095e-01),
    8: (43.548, 4.4685e-03, -8.3408e-02, 1.4781e-01, -1.7883e-01, 1.3582e-01, -6.294e-02, 1.7087e-02, -2.4437e-03, 1.3869e-04),
    9: (-1.0891, 9.5575e-02, -1.3991e-01, 1.873e-01, -1.7812e-01, 1.2379e-01, -5.612e-02, 1.5197e-02, -2.2249e-03, 1.3568e-04),
    10: (4.2237, -1.994e-01, 8.4751e-02, 4.871e-03, -1.1923e-02, 3.8126e-03, -6.1974e-04, 5.742e-05, -2.9088e-06, 6.3441e-08),
    11: (-7.7068, -1.3729e-01, 8.3447e-02, -4.0528e-02, 1.5061e-02, -4.0332e-03, 7.3023e-04, -8.3868e-05, 5.4936e-06, -1.5579e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12000986B2/embodiment-1")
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
