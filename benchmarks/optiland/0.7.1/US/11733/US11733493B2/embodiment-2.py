"""US11733493B2/embodiment-2: miniature camera lens, 5 elements, 3.224 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.224 / 2.4
HALF_FIELD = 44.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.094, None),  # 1: stop
    (1.896, 0.467, (1.5444, 55.82)),
    (4008.341, 0.15, None),
    (14.28, 0.198, (1.661, 20.53)),
    (2.93, 0.224, None),  # 5
    (6.808, 0.46, (1.5444, 55.82)),
    (8.322, 0.447, None),
    (-27.928, 0.452, (1.5346, 55.69)),
    (-1.279, 0.298, None),
    (8.049, 0.645, (1.5346, 55.69)),  # 10
    (1.34, 0.46, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.466, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.1046, 1.26e-02, 5.3998e-01, -6.7589e+00, 4.7704e+01, -2.1327e+02, 6.0393e+02, -1.0508e+03, 1.0245e+03, -4.2855e+02),
    3: (1118.8, -5.5555e-02, 1.2124e-01, -2.0837e+00, 1.4262e+01, -6.0279e+01, 1.5416e+02, -2.3276e+02, 1.914e+02, -6.5828e+01),
    4: (-1524.1, -2.6526e-03, 3.9127e-01, -4.0522e+00, 2.1167e+01, -6.8515e+01, 1.3905e+02, -1.7015e+02, 1.1518e+02, -3.3468e+01),
    5: (-6.5132, -7.1739e-02, 8.9276e-01, -4.6677e+00, 1.6711e+01, -4.022e+01, 6.3275e+01, -6.1621e+01, 3.3599e+01, -7.8462e+00),
    6: (-194.66, -1.9007e-01, 3.853e-01, -5.5423e-01, -2.5036e+00, 1.5277e+01, -3.8099e+01, 5.1639e+01, -3.7388e+01, 1.1414e+01),
    7: (-26.007, -2.2772e-01, 9.5797e-02, 7.9377e-01, -3.8093e+00, 8.3022e+00, -1.0694e+01, 8.2854e+00, -3.5846e+00, 6.6865e-01),
    8: (224.19, -8.8407e-02, 5.6587e-02, 1.5368e-01, -4.1115e-01, 4.5914e-01, -2.9589e-01, 1.1239e-01, -2.309e-02, 1.9682e-03),
    9: (-3.4428, -2.2028e-02, -5.8012e-02, 1.9961e-01, -2.6412e-01, 2.1479e-01, -1.0561e-01, 3.0035e-02, -4.5305e-03, 2.8014e-04),
    10: (-1.0167, 3.1575e-02, -1.3493e-01, 8.8713e-02, -2.9053e-02, 5.683e-03, -6.9529e-04, 5.2317e-05, -2.2186e-06, 4.0609e-08),
    11: (-2.1958, -8.0608e-02, 9.0596e-03, 5.3924e-03, -2.9923e-03, 7.2111e-04, -1.0121e-04, 8.5574e-06, -4.0312e-07, 8.0782e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11733493B2/embodiment-2")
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
