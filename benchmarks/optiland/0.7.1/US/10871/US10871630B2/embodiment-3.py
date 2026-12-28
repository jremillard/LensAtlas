"""US10871630B2/embodiment-3: miniature camera lens, 6 elements, 4.639 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.639 / 2
HALF_FIELD = 37.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.38, None),  # 1: stop
    (2.283, 0.249, (1.2612, 38)),
    (3.591, 0.029, None),
    (2.67, 0.625, (1.5813, 55.9)),
    (9.351, 0.224, None),  # 5
    (4.014, 0.267, (1.6216, 23.5)),
    (2.408, 0.288, None),
    (6.867, 0.307, (1.5045, 55.8)),
    (-12.22, 0.687, None),
    (-4.339, 0.26, (1.71, 21.4)),  # 10
    (-12.972, 0.238, None),
    (1.496, 0.997, (1.5051, 55.7)),
    (1.387409, 0.601, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.596, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.83357, -3.162172e-03, 7.772566e-03, -1.5301087e-02, 1.4788715e-02, -6.515165e-03, 8.944767e-03, 7.62e-04),
    3: (8.8624, -1.7815392e-02, -4.0513107e-02, 4.0060459e-02, 9.900602e-03, -1.3516152e-02, 4.954335e-03, -7.58143e-04),
    4: (2.1989, 2.1371698e-02, -3.2507776e-02, 6.526166e-03, 3.2608994e-02, -3.1012521e-02, 2.29096e-04, 3.236629e-03),
    5: (0.96015, -2.1898357e-02, 2.9930424e-02, -1.2949386e-01, 6.9365591e-02, 1.3768057e-02, -1.2847467e-02, -8.9207e-04),
    6: (-8.4881, -1.4556774e-01, -7.38353e-03, -4.5867904e-02, -3.7318394e-02, 8.8444055e-02, -3.0052862e-02, 3.013774e-03),
    7: (-9.4908, -2.5325022e-02, 1.8288381e-02, -1.5739663e-01, 1.7398563e-01, -1.3525213e-01, 3.7976613e-02, 5.019564e-03),
    8: (-160.52, 3.565916e-03, -2.6981527e-02, 5.5670929e-02, -6.4663115e-02, -6.266414e-03, 2.2986809e-02, -9.487264e-03),
    9: (54.061, -2.0210132e-02, -8.2321217e-02, 1.2379187e-01, -9.8095663e-02, 4.1950437e-02, -6.984909e-03, 1.11e-04),
    10: (-26.1, 1.4871597e-01, -2.9004926e-01, 3.9299704e-01, -4.3970442e-01, 3.0473982e-01, -1.16e-01, 1.79e-02),
    11: (-592.41, -1.1179914e-01, 2.1289335e-01, -2.6549579e-01, 1.7406184e-01, -6.531265e-02, 1.2630418e-02, -1.02e-03),
    12: (-11.232, -1.1179914e-01, 3.0345172e-02, -3.528525e-03, -2.34097e-05, 3.76135e-05, 2.1181e-06, -7.33e-07),
    13: (-5.8156, -1.367919e-01, 1.5851788e-02, -2.675886e-03, 1.84e-04, 3.09e-06, -6.43e-07, -1.39e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10871630B2/embodiment-3")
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
