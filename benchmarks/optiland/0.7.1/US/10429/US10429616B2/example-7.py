"""US10429616B2/example-7: miniature camera lens, 5 elements, 3.9 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 2.08
HALF_FIELD = 39.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2625, None),  # 1: stop
    (1.56011, 0.60767, (1.544, 55.86)),
    (23.0, 0.023, None),
    (8.66769, 0.231, (1.65, 21.54)),
    (2.65209, 0.36318, None),  # 5
    (28.68485, 0.46491, (1.535, 55.66)),
    (-200.0, 0.45545, None),
    (-25.61059, 0.63763, (1.535, 55.66)),
    (-1.33366, 0.33421, None),
    (-2.871, 0.487, (1.535, 55.66)),  # 10
    (1.8269, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.33527, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.240003e-02, -6.741343e-02, 1.144991e-01, -8.427047e-02, 0.0, 0.0, 0.0),
    3: (0.0, -1.966224e-01, 6.943538e-01, -9.039921e-01, 3.539739e-01, 0.0, 0.0, 0.0),
    4: (0.0, -2.029026e-01, 7.947761e-01, -9.609671e-01, 3.586809e-01, 2.269166e-02, 0.0, 0.0),
    5: (0.0, -3.010548e-02, 2.030602e-01, -8.507994e-02, -5.984523e-02, 7.97197e-02, 0.0, 0.0),
    6: (0.0, -1.418695e-01, -3.543066e-03, 9.911403e-02, -2.228508e-01, 1.788701e-01, 0.0, 0.0),
    7: (0.0, -1.128456e-01, -4.604748e-02, 8.652979e-02, -1.135003e-01, 5.826743e-02, 0.0, 0.0),
    8: (0.0, -1.786706e-02, -6.741885e-02, 1.122724e-01, -1.467424e-01, 9.823444e-02, -3.37092e-02, 4.827133e-03),
    9: (-7.402589, -1.880924e-01, 2.488454e-01, -2.333981e-01, 1.481235e-01, -5.422236e-02, 1.020253e-02, -7.684518e-04),
    10: (0.0, -1.113766e-01, 5.245606e-02, 1.131143e-03, -3.907493e-03, 7.177689e-04, -3.534959e-05, -8.121016e-07),
    11: (-13.53587, -7.10374e-02, 2.397357e-02, -4.915606e-03, 3.508867e-04, 2.894085e-05, -5.958222e-06, 2.718917e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10429616B2/example-7")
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
