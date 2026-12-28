"""US11215791B2/example-2: wide-angle lens, 6 elements, 2.75 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.75 / 2
HALF_FIELD = 59.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.4, (1.535, 55.66)),  # 1
    (14.0954, 0.625, None),
    (INF, 0.058, None),  # 3: stop
    (4.2868, 0.28, (1.661, 20.37)),
    (3.4733, 0.098, None),  # 5
    (10.5406, 0.697, (1.535, 55.66)),
    (-1.8518, 0.03, None),
    (2.5912, 0.311, (1.661, 20.37)),
    (1.9662, 0.434, None),
    (-2.7951, 1.06, (1.535, 55.66)),  # 10
    (-0.9007, 0.035, None),
    (1.9396, 0.545, (1.661, 20.37)),
    (0.779, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.612, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.985587e-02, -3.38545e-02, 1.077922e-02, -1.417758e-03, -5.461195e-04, 5.183807e-05, 0.0, 0.0, 0.0),
    2: (0.0, 1.340451e-01, -4.231559e-02, -5.482154e-02, 1.240017e-01, -1.076838e-01, 3.845643e-02, -4.66468e-03, 0.0, 0.0),
    4: (0.0, -4.317309e-02, -1.973424e-01, 8.597451e-01, -2.914177e+00, 4.662701e+00, -3.047314e+00, 0.0, 0.0, 0.0),
    5: (0.0, -4.61262e-02, -6.51132e-02, -1.413564e-01, 6.784773e-01, -1.237185e+00, 1.075756e+00, -3.929337e-01, 0.0, 0.0),
    6: (0.0, -2.296816e-02, -6.851421e-02, -3.254293e-02, 2.484332e-01, -1.945914e-01, 5.146519e-02, 0.0, 0.0, 0.0),
    7: (0.04313395, -6.955561e-02, 1.187834e-01, -3.190852e-01, 5.698161e-01, -7.301315e-01, 6.765945e-01, -3.944437e-01, 1.074495e-01, 0.0),
    8: (0.0, -1.069933e-01, 4.432611e-02, -1.405046e-01, 2.87165e-01, -2.846567e-01, 1.482152e-01, -3.897361e-02, 3.831072e-03, 0.0),
    9: (0.0, -5.47389e-02, -8.419842e-02, 9.761814e-02, -4.189803e-02, -7.128384e-04, 6.866279e-03, -2.339481e-03, 2.580139e-04, 0.0),
    10: (0.0, 1.20978e-01, -7.455951e-02, 3.511918e-02, -1.831981e-03, -3.635367e-03, 1.082646e-03, -1.061052e-04, 2.46335e-06, 0.0),
    11: (-3.228204, -1.18804e-03, -1.065916e-01, 1.669677e-01, -1.462131e-01, 8.015944e-02, -2.614912e-02, 4.90285e-03, -4.891953e-04, 2.017241e-05),
    12: (-0.4383716, -1.457445e-01, 4.26464e-02, -2.798684e-02, 1.633161e-02, -6.580546e-03, 1.701689e-03, -2.697473e-04, 2.435885e-05, -9.799331e-07),
    13: (-4.464339, -2.686984e-02, -1.338749e-02, 1.280815e-02, -5.605633e-03, 1.516164e-03, -2.657573e-04, 2.938177e-05, -1.864783e-06, 5.192794e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215791B2/example-2")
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
