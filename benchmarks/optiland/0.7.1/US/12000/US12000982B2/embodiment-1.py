"""US12000982B2/embodiment-1: miniature camera lens, 5 elements, 2.863 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.863 / 2.25
HALF_FIELD = 44.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.046, None),  # 1: stop
    (1.988, 0.695, (1.5444, 55.82)),
    (-8.595, 0.071, None),
    (-24.582, 0.21, (1.661, 20.53)),
    (4.03, 0.153, None),  # 5
    (8.717, 0.429, (1.5444, 55.82)),
    (12.895, 0.29, None),
    (-22.458, 0.646, (1.5346, 55.69)),
    (-0.97, 0.1, None),
    (1.489, 0.389, (1.5346, 55.69)),  # 10
    (0.56, 0.431, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.512, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.49209, -4.9367e-02, 7.3755e-01, -9.9588e+00, 7.8623e+01, -3.9151e+02, 1.2298e+03, -2.3651e+03, 2.5401e+03, -1.1668e+03),
    3: (123.89, -1.4854e-01, -1.6792e-01, 2.0254e+00, -2.783e+01, 1.7454e+02, -5.9567e+02, 1.1633e+03, -1.2288e+03, 5.4626e+02),
    4: (900.0, -1.6948e-01, 1.6524e-01, -9.9149e-01, -9.2971e+00, 8.0047e+01, -2.6846e+02, 4.8341e+02, -4.6795e+02, 1.9103e+02),
    5: (-2.3243, -1.3159e-01, 7.296e-01, -2.7834e+00, 3.4532e+00, 6.2494e+00, -3.2468e+01, 5.6723e+01, -4.9731e+01, 1.8435e+01),
    6: (59.64, -3.5297e-01, 9.0745e-01, -3.9712e+00, 1.6417e+01, -5.5313e+01, 1.2424e+02, -1.7654e+02, 1.4221e+02, -4.8106e+01),
    7: (-99.0, -2.849e-01, 3.2926e-01, -2.6033e+00, 1.27e+01, -3.6254e+01, 6.1915e+01, -6.3145e+01, 3.5385e+01, -8.2805e+00),
    8: (189.27, 1.1343e-01, -9.9887e-01, 3.0731e+00, -7.9073e+00, 1.4359e+01, -1.6785e+01, 1.1887e+01, -4.5894e+00, 7.3421e-01),
    9: (-1.9794, 5.7871e-02, -7.1889e-02, -5.0409e-01, 1.4625e+00, -2.1215e+00, 1.9497e+00, -1.065e+00, 3.0768e-01, -3.6026e-02),
    10: (-20.182, -4.4161e-01, 2.5252e-01, -1.0537e-01, 1.325e-01, -1.4173e-01, 8.051e-02, -2.4786e-02, 3.9559e-03, -2.5757e-04),
    11: (-3.5588, -2.9816e-01, 3.0256e-01, -2.1917e-01, 1.1061e-01, -3.8263e-02, 8.8058e-03, -1.2831e-03, 1.0679e-04, -3.8551e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12000982B2/embodiment-1")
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
