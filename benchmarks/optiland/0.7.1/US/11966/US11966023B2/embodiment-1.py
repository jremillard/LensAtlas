"""US11966023B2/embodiment-1: miniature camera lens, 8 elements, 6.769 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.769 / 2.48
HALF_FIELD = 23.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.71, None),  # 1: stop
    (1.616, 0.994, (1.5439, 55.95)),
    (-5.153, 0.025, None),
    (-8.929, 0.21, (1.67, 19.39)),
    (-6.645, 0.083, None),  # 5
    (-12.728, 0.2, (1.6153, 25.94)),
    (1.528, 0.076, None),
    (5.779, 0.233, (1.67, 19.39)),
    (14.366, 0.365, None),
    (-18.58, 0.2, (1.5439, 55.95)),  # 10
    (9.783, 0.028, None),
    (39.497, 0.242, (1.67, 19.39)),
    (-22.341, 1.738, None),
    (-5.172, 0.394, (1.67, 19.39)),
    (-4.246, 0.106, None),  # 15
    (-2.291, 0.551, (1.5439, 55.95)),
    (-3.675, 0.081, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.413, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.10958, -2.3193e-03, -2.7344e-03, 7.4609e-03, -1.7051e-02, 2.0915e-02, -1.543e-02, 5.85e-03, -7.7322e-04, -1.1957e-04),
    3: (-88.526, 6.675e-02, -1.0578e-01, 2.1529e-01, -2.6911e-01, 1.9607e-01, -8.1838e-02, 1.5972e-02, -4.9625e-05, -3.223e-04),
    4: (-8.9771, 8.8349e-02, -1.5581e-01, 3.2157e-01, -3.7147e-01, 2.7092e-01, -1.3053e-01, 4.5562e-02, -1.1119e-02, 1.1233e-03),
    5: (0.24981, 2.4709e-01, -4.2164e-01, 5.2113e-01, -3.0319e-01, 4.8576e-02, -1.9266e-02, 7.8701e-02, -4.5122e-02, 3.5295e-03),
    6: (-99.0, 1.9354e-01, -2.7016e-01, -7.1016e-01, 3.4855e+00, -6.7094e+00, 7.4766e+00, -5.0118e+00, 1.8866e+00, -3.077e-01),
    7: (-9.3932, -3.3914e-02, 5.0726e-01, -2.3829e+00, 4.7893e+00, -5.853e+00, 4.9852e+00, -3.1272e+00, 1.3168e+00, -2.6781e-01),
    8: (-31.495, -1.6805e-02, 7.2122e-01, -1.385e+00, -4.3782e-01, 6.8193e+00, -1.4151e+01, 1.4695e+01, -8.0672e+00, 1.8534e+00),
    9: (99.058, 1.9836e-01, 1.5172e-01, 1.0842e-01, -2.4564e+00, 1.0506e+01, -2.2769e+01, 2.7393e+01, -1.7519e+01, 4.6404e+00),
    10: (98.967, -3.6718e-02, -2.9842e-01, -2.1269e-01, 1.7275e+00, -5.4544e+00, 1.2426e+01, -1.7522e+01, 1.3519e+01, -4.3718e+00),
    11: (-98.996, -7.4244e-02, -4.496e-02, -2.1699e-01, -5.9716e-02, 1.8217e+00, -3.8465e+00, 3.8562e+00, -1.954e+00, 3.8995e-01),
    12: (99.0, -6.2834e-02, 3.28e-01, -3.6266e-01, 3.3798e-01, -5.2867e-01, 6.7747e-01, -4.7986e-01, 1.6962e-01, -2.3462e-02),
    13: (-96.576, -2.3681e-02, 1.5807e-01, -1.5184e-01, 4.9709e-01, -1.1379e+00, 1.274e+00, -7.5196e-01, 2.2606e-01, -2.7191e-02),
    14: (1.6246, -3.9007e-02, 3.7241e-02, -7.2386e-02, 6.8881e-02, -3.7982e-02, 1.3242e-02, -2.8471e-03, 3.4133e-04, -1.7376e-05),
    15: (1.4271, -1.37e-02, -1.8941e-02, -3.5616e-03, 2.1062e-02, -1.6829e-02, 6.7321e-03, -1.476e-03, 1.6876e-04, -7.8851e-06),
    16: (-4.224, 1.1953e-02, -1.2231e-01, 1.6358e-01, -1.085e-01, 4.22e-02, -1.0069e-02, 1.4516e-03, -1.1597e-04, 3.9378e-06),
    17: (-9.6428, -1.8019e-02, -5.2742e-02, 7.4647e-02, -4.8211e-02, 1.8339e-02, -4.3978e-03, 6.5771e-04, -5.6311e-05, 2.1137e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11966023B2/embodiment-1")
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
