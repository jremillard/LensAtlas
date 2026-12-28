"""US12455434B2/example-11: miniature camera lens, 8 elements, 7.758 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.758 / 2.28
HALF_FIELD = 36.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.339, None),  # 1: stop
    (2.636, 0.683, (1.544, 56.44)),
    (8.305, 0.034, None),
    (3.816, 0.197, (1.671, 19.24)),
    (2.864, 0.238, None),  # 5
    (6.762, 0.682, (1.544, 56.44)),
    (21.411, 0.672, None),
    (-10.505, 0.29, (1.544, 56.44)),
    (-11.801, 0.98, None),
    (-4.491, 0.312, (1.671, 19.24)),  # 10
    (-5.008, 0.079, None),
    (-17.985, 0.57, (1.567, 37.4)),
    (98.631, 0.204, None),
    (6.99, 0.363, (1.535, 55.69)),
    (5.867, 0.135, None),  # 15
    (2.413, 0.793, (1.535, 55.69)),
    (2.052, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.446, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.777598, 2.185268e-03, 4.865591e-03, -9.590235e-05, -6.512245e-03, 8.256127e-03, -4.948077e-03, 1.612884e-03, -2.745124e-04, 1.870686e-05),
    3: (0.0, -2.265599e-02, 4.624044e-02, -3.556958e-02, 8.866609e-03, 8.247384e-03, -8.521179e-03, 3.502351e-03, -7.270678e-04, 6.180367e-05),
    4: (-1.147998, -4.578381e-02, 5.229152e-02, -4.233878e-02, 1.406023e-02, 6.570394e-03, -8.384952e-03, 3.498195e-03, -7.031838e-04, 5.677007e-05),
    5: (-3.29893, -5.677689e-03, 1.61357e-02, -3.35261e-02, 5.845872e-02, -6.360876e-02, 4.274909e-02, -1.699103e-02, 3.632925e-03, -3.216409e-04),
    6: (0.0, 2.140185e-02, -1.646853e-02, 3.05903e-02, -2.189809e-02, 3.29083e-03, 6.578906e-03, -4.797666e-03, 1.312491e-03, -1.30367e-04),
    7: (0.0, -5.313327e-03, 2.814234e-02, -5.746067e-02, 7.225895e-02, -5.136715e-02, 1.910205e-02, -2.151978e-03, -6.645505e-04, 1.655125e-04),
    8: (0.0, -4.631178e-02, 2.785551e-03, -1.159757e-02, 1.431949e-02, -9.405884e-03, 1.186187e-03, 2.120648e-03, -1.165998e-03, 1.846752e-04),
    9: (0.0, -4.253547e-02, 1.083307e-02, -8.477206e-03, -6.72234e-03, 1.904733e-02, -1.665407e-02, 7.492883e-03, -1.747217e-03, 1.671788e-04),
    10: (0.0, -7.285437e-02, 4.285243e-02, -1.864586e-02, -1.123352e-03, 6.975934e-03, -4.009112e-03, 1.007687e-03, -1.028962e-04, 1.21473e-06),
    11: (0.0, -7.190494e-02, 4.827327e-02, -2.656713e-02, 4.898994e-03, 3.375874e-03, -2.487436e-03, 6.955415e-04, -9.298546e-05, 4.934077e-06),
    12: (0.0, 2.849765e-02, -7.875861e-04, -1.326968e-02, 8.013854e-03, -2.661735e-03, 5.705346e-04, -8.132144e-05, 6.862196e-06, -2.439501e-07),
    13: (0.0, -3.795298e-03, 1.615638e-02, -9.967868e-03, 2.421752e-03, -2.289035e-04, -1.647659e-05, 6.10556e-06, -5.527009e-07, 1.768615e-08),
    14: (-1.598327, -2.564487e-02, 1.004585e-02, -6.607013e-03, 2.217376e-03, -4.585966e-04, 5.898961e-05, -4.487229e-06, 1.837032e-07, -3.122527e-09),
    15: (0.0, -3.675565e-03, -2.180422e-03, -1.539932e-03, 7.345109e-04, -1.543718e-04, 1.813695e-05, -1.208822e-06, 4.267634e-08, -6.196761e-10),
    16: (-1.175311, -1.025329e-01, 3.080505e-02, -7.603191e-03, 1.256611e-03, -1.310198e-04, 8.550575e-06, -3.398522e-07, 7.54617e-09, -7.202173e-11),
    17: (-4.539581, -5.188153e-02, 1.291241e-02, -2.664224e-03, 3.707843e-04, -3.272748e-05, 1.818438e-06, -6.210316e-08, 1.195999e-09, -9.913037e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455434B2/example-11")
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
