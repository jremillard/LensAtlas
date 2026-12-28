"""US10761296B2/example-2: miniature camera lens, 4 elements, 4.33 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.33 / 2.1
HALF_FIELD = 37.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, None),  # 1: stop
    (-17.7675, 1.1347, (1.544, 55.57)),
    (-2.653, 0.4065, None),
    (5.1539, 0.485, (1.65, 21.54)),
    (2.5775, 0.329, None),  # 5
    (-12.0037, 3.3265, (1.535, 55.66)),
    (-1.6293, 0.05, None),
    (1.6195, 0.6161, (1.65, 21.54)),
    (0.9547, 1.3, None),
    (INF, 0.665, (1.517, 64.17)),  # 10
    (INF, 0.4881, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.729881e-02, 1.895465e-03, -1.812889e-02, 1.353093e-02, -5.432281e-03, 2.264463e-05),
    3: (0.9293548, -5.186648e-02, 3.615508e-02, -2.226373e-02, 7.685446e-03, -1.388732e-03, -2.7721e-06),
    4: (0.01113224, -1.494606e-01, 4.861634e-02, -1.239077e-02, 1.596797e-03, -1.216047e-04, 1.14712e-06),
    5: (-3.117854, -8.868712e-02, 3.025477e-02, -7.676611e-03, 1.243508e-03, -8.707941e-05, 4.543609e-09),
    6: (0.0, 3.075017e-02, -1.683571e-02, 4.782995e-03, -5.972026e-04, 2.768492e-05, 2.207716e-10),
    7: (-0.8423574, 3.452781e-02, -8.41141e-03, 1.511467e-03, -1.529317e-04, 6.820812e-06, -3.496293e-11),
    8: (-3.04048, -1.368847e-02, -9.611829e-04, 2.096578e-04, -3.743564e-06, -1.461607e-06, 2.744112e-09),
    9: (-2.295416, -1.89537e-02, 8.817792e-04, 1.306055e-04, -2.167075e-05, 8.178798e-07, -1.841091e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10761296B2/example-2")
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
