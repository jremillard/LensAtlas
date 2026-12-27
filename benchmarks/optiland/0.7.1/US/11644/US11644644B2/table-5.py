"""US11644644B2/table-5: miniature camera lens, 3 elements, 1.788 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.788 / 2.45
HALF_FIELD = 44.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.368, None),  # 1: stop
    (2.708, 0.317, (1.5444, 55.82)),
    (-6.617, 0.624, None),
    (-1.35, 0.524, (1.5444, 55.82)),
    (-0.567, 0.053, None),  # 5
    (0.772, 0.243, (1.64, 23.54)),
    (0.446, 0.619, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (9.4709, -7.6398e-01, 1.92e+01, -3.3552e+02, 3.285e+03, -1.9301e+04, 6.9522e+04, -1.5039e+05, 1.793e+05, -9.0506e+04),
    3: (104.54, -1.0618e+00, 3.1596e+01, -6.1622e+02, 8.0532e+03, -7.0927e+04, 4.1119e+05, -1.4903e+06, 3.0381e+06, -2.645e+06),
    4: (-2.5891, -2.2837e-01, 2.65e+00, -6.2196e+01, 5.5868e+02, -2.935e+03, 9.4206e+03, -1.7658e+04, 1.7635e+04, -7.2288e+03),
    5: (-2.3986, 8.3305e-02, -1.0635e+01, 1.0518e+02, -6.5744e+02, 2.6216e+03, -6.591e+03, 1.0018e+04, -8.3289e+03, 2.8955e+03),
    6: (-1.7966, -1.0893e+00, 1.3726e+00, -1.0815e+00, 7.5051e-01, -7.6432e-01, 7.7307e-01, -4.7805e-01, 1.534e-01, -1.9805e-02),
    7: (-2.8566, -6.6552e-01, 1.0697e+00, -1.3531e+00, 1.3425e+00, -1.0086e+00, 5.3208e-01, -1.811e-01, 3.5447e-02, -3.0329e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11644644B2/table-5")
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
