"""US10795130B2/embodiment-2: miniature camera lens, 6 elements, 4.263 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.263 / 1.9
HALF_FIELD = 39.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.262, None),  # 1: stop
    (2.202, 0.338, (2.0993, 52.2)),
    (3.021, 0.151, None),
    (6.988, 0.436, (1.6405, 70)),
    (34.413, 0.04, None),  # 5
    (6.822, 0.451, (2.0995, 25.96)),
    (3.198, 0.183, None),
    (6.886, 0.423, (1.5058, 70)),
    (-10.424, 0.382, None),
    (-4.697, 0.364, (1.5309, 40)),  # 10
    (-7.407, 0.265, None),
    (1.461, 0.86, (1.5102, 40)),
    (1.432383, 0.632, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.628, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.13448, -1.1767943e-02, 6.52174e-03, -1.2664655e-02, 1.4597614e-02, -9.707527e-03, 3.93902e-03, -1.127184e-03),
    3: (3.3786, -2.1868146e-02, -4.7849718e-02, 3.826495e-02, 5.905192e-03, -1.3079166e-02, 3.449834e-03, -1.635597e-03),
    4: (8.2553, 2.1639058e-02, -3.21509e-02, 9.932722e-03, 4.5122295e-02, -2.426153e-02, -1.219209e-03, -1.74873e-05),
    5: (674.22, -6.398351e-03, 2.395516e-02, -1.2192885e-01, 7.5865978e-02, 1.4680163e-02, -1.5185442e-02, -1.83949e-04),
    6: (25.837, -8.7314284e-02, 1.7151e-02, -3.9750514e-02, -3.4879448e-02, 8.5279985e-02, -3.1483742e-02, 3.00423e-04),
    7: (-19.122, -6.529701e-03, 3.9790744e-02, -1.3836291e-01, 1.9435653e-01, -1.2802947e-01, 3.3920606e-02, 5.99244e-04),
    8: (-58.236, -2.0088024e-02, -2.02601e-03, 6.9304361e-02, -6.1953133e-02, -3.670941e-03, 2.6395449e-02, -9.918675e-03),
    9: (50.878, -1.7172625e-02, -7.3916747e-02, 1.2851821e-01, -9.665366e-02, 4.1938735e-02, -7.322477e-03, -2.99988e-04),
    10: (-83.651, 1.0029073e-01, -2.9217158e-01, 3.9699914e-01, -4.3790792e-01, 3.0492658e-01, -1.1615682e-01, 1.7962773e-02),
    11: (7.0843, -1.1401908e-01, 2.0941133e-01, -2.6321925e-01, 1.7454779e-01, -6.5165747e-02, 1.27e-02, -9.75e-04),
    12: (-7.5104, -1.1401908e-01, 2.9505315e-02, -3.46471e-03, 3.97882e-05, 4.54e-05, 2.45e-06, -1.09e-06),
    13: (-4.416, -1.237629e-01, 1.8166893e-02, -2.748508e-03, 1.77673e-04, 2.19e-06, -7.33e-07, 1.69e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10795130B2/embodiment-2")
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
