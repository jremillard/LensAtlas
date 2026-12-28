"""US11567296B2/embodiment-5: miniature camera lens, 4 elements, 2.822 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.822 / 2.04
HALF_FIELD = 38.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.403, 0.802, (1.5444, 55.82)),
    (156.843, 0.251, None),
    (-1.917, 0.291, (1.6359, 23.82)),
    (-9.986, 0.234, None),  # 5
    (21.102, 0.668, (1.5444, 55.82)),
    (-0.762, 0.048, None),
    (2.828, 0.35, (1.5438, 56.03)),
    (0.563, 0.506, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.4593, 2.0878e-01, 7.4588e-01, -7.8961e+00, 3.5555e+01, -8.8912e+01, 1.1603e+02, -6.1859e+01),
    3: (997.71, -2.7407e-01, -1.549e-02, -1.5315e-01, -1.3824e+00, 2.9653e+00, 1.5325e+00, -4.3968e+00),
    4: (-46.752, -1.138e+00, 1.3838e+00, -2.3102e+00, 8.9457e+00, -2.1246e+01, 3.021e+01, -1.924e+01),
    5: (50.186, -2.5708e-01, -7.3865e-01, 5.3829e+00, -1.4297e+01, 2.2599e+01, -1.8661e+01, 6.1077e+00),
    6: (-10.236, 1.6693e-01, -6.5662e-01, 1.185e+00, -1.2115e+00, 6.9651e-01, -2.1019e-01, 1.9958e-02),
    7: (-1.1545, 8.5232e-01, -1.6828e+00, 2.2238e+00, -1.6534e+00, 6.9132e-01, -1.5661e-01, 1.5138e-02),
    8: (-217.81, -3.064e-01, -8.395e-02, 4.4942e-01, -3.5547e-01, 1.3226e-01, -2.4666e-02, 1.8588e-03),
    9: (-5.2225, -3.0017e-01, 2.9812e-01, -2.1625e-01, 1.0328e-01, -3.0315e-02, 4.8819e-03, -3.2744e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567296B2/embodiment-5")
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
