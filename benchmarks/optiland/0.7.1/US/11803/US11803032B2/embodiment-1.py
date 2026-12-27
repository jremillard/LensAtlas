"""US11803032B2/embodiment-1: miniature camera lens, 5 elements, 3.285 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.285 / 2.5
HALF_FIELD = 41.175

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (2.231, 1.217, (1.5444, 55.82)),
    (-13.092, 0.095, None),
    (3.3, 0.228, (1.67, 19.39)),
    (3.054, 0.39, None),  # 5
    (-1.118, 0.247, (1.67, 19.39)),
    (-1.723, 0.03, None),
    (1.92, 0.483, (1.5444, 55.82)),
    (-2.627, 0.334, None),
    (-26.754, 0.361, (1.5346, 55.69)),  # 10
    (1.141, 0.364, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.413, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-14.467, 8.8134e-02, 3.9966e-01, -4.9522e+00, 2.4871e+01, -6.1511e+01, 3.4472e+01, 1.7592e+02, -3.9066e+02, 2.4891e+02),
    3: (22.153, -3.9442e-01, -4.5947e-01, 3.5365e+00, 2.1764e+00, -5.9142e+01, 2.0117e+02, -3.3324e+02, 2.8295e+02, -9.855e+01),
    4: (-60.778, -9.0401e-02, -1.9684e+00, 4.3421e+00, 1.5499e+01, -1.0197e+02, 2.5166e+02, -3.3616e+02, 2.3879e+02, -7.0523e+01),
    5: (-65.769, 3.9322e-01, -1.9655e+00, 4.1258e+00, -3.1242e+00, -1.4995e-01, -3.9474e+00, 1.5102e+01, -1.6412e+01, 6.0586e+00),
    6: (-12.647, -1.8191e-02, 2.1025e+00, -8.4634e+00, 1.7088e+01, -2.3586e+01, 2.7679e+01, -2.7518e+01, 1.7764e+01, -5.0271e+00),
    7: (-11.731, 1.0166e-02, -1.6957e-02, 3.8375e+00, -1.8943e+01, 4.1029e+01, -4.9161e+01, 3.3945e+01, -1.2692e+01, 1.9958e+00),
    8: (-13.802, -1.5643e-01, 4.9967e-01, -6.6141e-01, 3.3735e-01, 9.5262e-02, -2.2628e-01, 1.1343e-01, -2.2045e-02, 1.1878e-03),
    9: (-0.22823, 3.3315e-01, -9.3113e-01, 1.9266e+00, -2.1051e+00, 1.3247e+00, -5.048e-01, 1.1548e-01, -1.4612e-02, 7.861e-04),
    10: (85.598, -2.3303e-01, -1.2236e-01, 3.7856e-01, -2.6477e-01, 8.9026e-02, -1.4932e-02, 8.58e-04, 6.8453e-05, -8.379e-06),
    11: (-6.9088, -1.7612e-01, 1.1145e-01, -5.0319e-02, 1.6687e-02, -4.4297e-03, 8.6817e-04, -1.0845e-04, 7.2313e-06, -1.7844e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11803032B2/embodiment-1")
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
