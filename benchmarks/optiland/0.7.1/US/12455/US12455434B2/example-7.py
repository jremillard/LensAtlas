"""US12455434B2/example-7: miniature camera lens, 8 elements, 7.756 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.756 / 2.29
HALF_FIELD = 36.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.373, None),  # 1: stop
    (2.596, 0.714, (1.544, 56.44)),
    (8.794, 0.043, None),
    (3.966, 0.245, (1.671, 19.24)),
    (2.857, 0.2, None),  # 5
    (6.428, 0.702, (1.544, 56.44)),
    (15.854, 0.639, None),
    (192.07, 0.314, (1.544, 56.44)),
    (74.077, 0.973, None),
    (-4.697, 0.388, (1.671, 19.24)),  # 10
    (-4.726, 0.02, None),
    (-8.944, 0.508, (1.535, 55.69)),
    (-56.465, 0.128, None),
    (6.934, 0.42, (1.535, 55.69)),
    (5.929, 0.186, None),  # 15
    (2.432, 0.675, (1.535, 55.69)),
    (2.092, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.443, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7658045, 2.353069e-03, 4.767103e-03, -9.197408e-05, -6.514064e-03, 8.259139e-03, -4.947162e-03, 1.613144e-03, -2.745124e-04, 1.870825e-05),
    3: (0.0, -2.288233e-02, 4.624566e-02, -3.553739e-02, 8.881574e-03, 8.251944e-03, -8.520976e-03, 3.502234e-03, -7.270678e-04, 6.169739e-05),
    4: (-1.201557, -4.567659e-02, 5.222547e-02, -4.233673e-02, 1.407241e-02, 6.574768e-03, -8.384777e-03, 3.497582e-03, -7.031838e-04, 5.652595e-05),
    5: (-3.315639, -5.749449e-03, 1.629331e-02, -3.349957e-02, 5.846854e-02, -6.36112e-02, 4.274508e-02, -1.699231e-02, 3.632925e-03, -3.220763e-04),
    6: (0.0, 2.222567e-02, -1.551785e-02, 3.067279e-02, -2.196693e-02, 3.283271e-03, 6.577907e-03, -4.798606e-03, 1.312491e-03, -1.306269e-04),
    7: (0.0, -4.0515e-03, 2.87539e-02, -5.724514e-02, 7.227788e-02, -5.140536e-02, 1.910179e-02, -2.144599e-03, -6.645505e-04, 1.638799e-04),
    8: (0.0, -4.51232e-02, 3.599379e-03, -1.186345e-02, 1.428526e-02, -9.405853e-03, 1.197627e-03, 2.117812e-03, -1.165998e-03, 1.843871e-04),
    9: (0.0, -4.074083e-02, 1.079819e-02, -8.55662e-03, -6.72457e-03, 1.905919e-02, -1.665003e-02, 7.492959e-03, -1.747217e-03, 1.673737e-04),
    10: (0.0, -6.748687e-02, 4.211959e-02, -1.868771e-02, -9.491581e-04, 6.937629e-03, -4.007217e-03, 1.008318e-03, -1.028962e-04, 1.224075e-06),
    11: (0.0, -6.62902e-02, 4.879809e-02, -2.652863e-02, 4.903957e-03, 3.376671e-03, -2.487819e-03, 6.952693e-04, -9.298546e-05, 4.921892e-06),
    12: (0.0, 3.044903e-02, -2.89748e-04, -1.326537e-02, 8.010084e-03, -2.662027e-03, 5.705887e-04, -8.141454e-05, 6.862196e-06, -2.415309e-07),
    13: (0.0, -1.59361e-03, 1.595515e-02, -9.891644e-03, 2.415007e-03, -2.29162e-04, -1.646287e-05, 6.110629e-06, -5.527009e-07, 1.762356e-08),
    14: (0.1630952, -2.474052e-02, 1.013554e-02, -6.615503e-03, 2.217667e-03, -4.585907e-04, 5.898648e-05, -4.487803e-06, 1.837032e-07, -3.126008e-09),
    15: (0.0, -3.511985e-03, -2.096549e-03, -1.53676e-03, 7.34393e-04, -1.543936e-04, 1.813877e-05, -1.208873e-06, 4.267634e-08, -6.194083e-10),
    16: (-1.173598, -1.024218e-01, 3.080652e-02, -7.602873e-03, 1.256609e-03, -1.310203e-04, 8.550543e-06, -3.398532e-07, 7.54617e-09, -7.202225e-11),
    17: (-4.640814, -5.2608e-02, 1.290854e-02, -2.665275e-03, 3.708329e-04, -3.272539e-05, 1.818382e-06, -6.211105e-08, 1.195999e-09, -9.871533e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455434B2/example-7")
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
