"""US11487090B2/embodiment-4: miniature camera lens, 5 elements, 3.454 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.454 / 2.05
HALF_FIELD = 39.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.232, None),  # 1: stop
    (1.448, 0.49, (1.5444, 55.82)),
    (7.073, 0.086, None),
    (2.736, 0.23, (1.661, 20.53)),
    (1.633, 0.427, None),  # 5
    (-524.54, 0.412, (1.5444, 55.82)),
    (-25.105, 0.378, None),
    (-8.369, 0.49, (1.5444, 55.82)),
    (-0.993, 0.314, None),
    (-5.502, 0.298, (1.5346, 55.69)),  # 10
    (1.185, 0.422, None),
    (INF, 0.3, (1.5168, 64.21)),
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.30045, -1.2057e-02, -3.5175e-01, 3.3739e+00, -1.5502e+01, 4.1538e+01, -6.8874e+01, 6.9518e+01, -3.887e+01, 9.0811e+00),
    3: (36.86, -1.3629e-01, -2.3811e-01, 5.0376e+00, -2.8675e+01, 9.3039e+01, -1.8659e+02, 2.2722e+02, -1.5365e+02, 4.3989e+01),
    4: (-8.486, -1.9675e-01, 5.9274e-01, -3.2846e+00, 2.0672e+01, -7.5247e+01, 1.5818e+02, -1.9516e+02, 1.3284e+02, -3.9252e+01),
    5: (-3.3067, -1.2172e-01, 1.2473e+00, -7.9245e+00, 4.0171e+01, -1.3077e+02, 2.6786e+02, -3.3649e+02, 2.3906e+02, -7.4435e+01),
    6: (998.63, -2.0581e-01, 8.3758e-01, -8.786e+00, 4.475e+01, -1.3425e+02, 2.4886e+02, -2.8306e+02, 1.8224e+02, -5.0709e+01),
    7: (88.749, -1.3546e-01, -1.5607e-01, -1.3849e-01, 3.056e+00, -1.2891e+01, 2.6085e+01, -2.8356e+01, 1.5867e+01, -3.564e+00),
    8: (-117.09, -5.7565e-02, 2.0079e-01, -6.9417e-01, 1.3059e+00, -1.528e+00, 1.0885e+00, -4.5272e-01, 1.01e-01, -9.3521e-03),
    9: (-5.3455, -2.5664e-01, 4.6982e-01, -5.9532e-01, 6.1182e-01, -4.1479e-01, 1.7448e-01, -4.4525e-02, 6.4135e-03, -4.0541e-04),
    10: (-20.482, -3.2029e-01, 3.4561e-01, -2.6435e-01, 1.5508e-01, -6.1729e-02, 1.5728e-02, -2.4568e-03, 2.1471e-04, -8.0493e-06),
    11: (-9.2526, -1.9413e-01, 1.688e-01, -1.0871e-01, 4.66e-02, -1.2865e-02, 2.1122e-03, -1.7009e-04, 2.0391e-06, 3.628e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11487090B2/embodiment-4")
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
