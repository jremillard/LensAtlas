"""US11209619B2/embodiment-3: miniature camera lens, 3 elements, 2.309 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.309 / 2.2
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.088, None),  # 1: stop
    (1.013, 0.482, (1.5446, 56.04)),
    (92.873, 0.262, None),
    (-0.666, 0.231, (1.6614, 20.41)),
    (-1.011, 0.328, None),  # 5
    (1.338, 0.638, (1.5352, 56.12)),
    (1.629, 0.574, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.16, 1.1736e+00, -9.1032e+00, 9.1298e+01, -5.9403e+02, 2.0419e+03, -3.3938e+03, 1.934e+03),
    3: (-941.34, -9.928e-01, 1.0721e+01, -1.6128e+02, 1.1794e+03, -4.69e+03, 9.5919e+03, -7.8596e+03),
    4: (-0.41413, -5.2655e-01, -7.6669e-01, -1.9175e+01, 8.0428e+02, -6.1135e+03, 2.0197e+04, -2.5684e+04),
    5: (-1.1665, -9.9525e-01, 5.7388e+00, -3.9064e+00, -1.0704e+02, 8.1652e+02, -2.1372e+03, 1.8929e+03),
    6: (-18.332, -1.7052e-01, -9.5777e-02, 3.8448e-01, -3.252e-01, 1.0994e-01, -9.2553e-03, -1.4525e-03),
    7: (-0.86872, -3.3753e-01, 9.4467e-02, 1.3692e-01, -2.4207e-01, 1.6429e-01, -5.3198e-02, 6.6624e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209619B2/embodiment-3")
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
