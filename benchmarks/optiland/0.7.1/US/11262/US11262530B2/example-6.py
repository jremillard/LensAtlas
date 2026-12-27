"""US11262530B2/example-6: camera lens, 4 elements, 12 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 12 / 2.8
HALF_FIELD = 12.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (2.6101, 1.309, (1.553, 71.68)),
    (21.689, 0.2171, None),
    (INF, -0.1741, None),  # 4: stop
    (11.0124, 0.3, (1.661, 20.37)),  # 5
    (5.0186, 1.7098, None),
    (-13.0628, 0.3, (1.535, 55.66)),
    (7.2164, 0.7491, None),
    (INF, 0.4116, (1.661, 20.37)),
    (INF, 0.05, None),  # 10
    (10.8284, 0.3, (1.535, 55.66)),
    (13.1968, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.258, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.924316e-04, -1.684336e-04, -5.793915e-05, -2.45347e-06, 0.0, 0.0, 0.0),
    3: (0.0, -1.147623e-03, 1.461546e-03, -1.322531e-04, -1.703886e-05, -8.996783e-08, -2.6149e-08, 0.0),
    5: (0.0, -1.905004e-02, 1.736622e-02, -5.3495e-03, 9.817e-04, -9.245059e-05, 0.0, 0.0),
    6: (-6.08, -1.756461e-02, 2.976244e-02, -1.749609e-02, 8.391846e-03, -2.773491e-03, 5.313835e-04, -4.593963e-05),
    7: (0.0, -6.738738e-02, 4.100722e-02, 8.067919e-02, -1.399091e-01, 9.078331e-02, -2.749752e-02, 3.187747e-03),
    8: (0.0, -1.095502e-01, 1.631097e-01, -9.332872e-02, 1.638625e-02, 5.871895e-03, -1.844373e-03, 0.0),
    9: (0.0, -8.571128e-02, 7.132122e-02, -1.477621e-03, -5.887492e-02, 3.197182e-02, -5.106155e-03, 1.356969e-04),
    10: (0.0, -3.135403e-01, 5.43148e-01, -4.90797e-01, 2.262353e-01, -5.351967e-02, 5.329476e-03, -2.083138e-05),
    11: (0.0, -3.907639e-01, 6.41287e-01, -6.255188e-01, 3.673216e-01, -1.256184e-01, 2.301281e-02, -1.741061e-03),
    12: (-9.0, -8.21222e-02, 5.44033e-02, -4.64521e-02, 3.891956e-02, -1.81573e-02, 4.086032e-03, -3.517601e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262530B2/example-6")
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
