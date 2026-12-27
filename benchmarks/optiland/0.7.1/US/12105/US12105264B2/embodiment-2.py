"""US12105264B2/embodiment-2: wide-angle lens, 5 elements, 2.782 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.782 / 2.43
HALF_FIELD = 45.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.002, None),  # 1: stop
    (2.698, 0.408, (1.5444, 55.82)),
    (-6.934, 0.345, None),
    (-14.069, 0.262, (1.661, 20.53)),
    (3.479, 0.069, None),  # 5
    (4.01, 0.355, (1.5661, 37.71)),
    (3.118, 0.226, None),
    (-93.335, 0.467, (1.5444, 55.82)),
    (-0.909, 0.049, None),
    (1.155, 0.399, (1.5438, 56.03)),  # 10
    (0.577, 0.666, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.598, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-9.0884, -6.5326e-02, -3.3159e-01, 1.0052e+01, -1.4559e+02, 1.0485e+03, -4.2899e+03, 1.0083e+04, -1.2681e+04, 6.6131e+03),
    3: (71.724, -7.0051e-02, -3.9652e+00, 5.6231e+01, -4.5136e+02, 2.1654e+03, -6.3669e+03, 1.1248e+04, -1.0955e+04, 4.5195e+03),
    4: (86.299, -2.0308e-01, -5.6933e-01, -1.2947e+00, 3.5633e+01, -2.0574e+02, 6.0354e+02, -9.7412e+02, 8.2391e+02, -2.8636e+02),
    5: (-40.556, -7.5693e-02, -3.8842e-01, 1.946e+00, -2.0819e+00, -7.4746e+00, 2.7342e+01, -3.7657e+01, 2.5001e+01, -6.7178e+00),
    6: (-395.35, 9.1255e-03, -8.4735e-01, 2.124e+00, 2.3415e+00, -1.8415e+01, 3.3844e+01, -3.0093e+01, 1.3508e+01, -2.505e+00),
    7: (-144.67, -1.2082e-01, -5.8182e-01, 1.3635e+00, -1.1653e+00, -2.1119e+00, 7.8695e+00, -1.0353e+01, 6.472e+00, -1.5715e+00),
    8: (-1000.1, 1.8443e-01, -4.9001e-01, 8.6956e-01, -1.6863e+00, 2.4754e+00, -2.3207e+00, 1.3211e+00, -4.1611e-01, 5.5326e-02),
    9: (-0.72927, 5.8849e-01, -1.0236e+00, 2.0775e+00, -3.1335e+00, 3.1728e+00, -2.0178e+00, 7.706e-01, -1.6212e-01, 1.451e-02),
    10: (-3.351, -2.5013e-01, -4.9062e-02, 1.98e-01, -1.5364e-01, 6.4164e-02, -1.5689e-02, 2.2365e-03, -1.7829e-04, 6.8355e-06),
    11: (-3.0466, -2.1125e-01, 1.387e-01, -7.354e-02, 3.0131e-02, -9.4148e-03, 2.1263e-03, -3.2132e-04, 2.8552e-05, -1.1109e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12105264B2/embodiment-2")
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
