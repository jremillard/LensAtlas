"""US12124005B2/example-6: miniature camera lens, 5 elements, 6.17 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.17 / 2.4
HALF_FIELD = 20.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.7025, None),  # 1: stop
    (1.4485, 0.9545, (1.544, 56.44)),
    (14.5071, 0.135, None),
    (3.3989, 0.205, (1.671, 19.24)),
    (1.7105, 0.295, None),  # 5
    (4.9753, 0.222, (1.535, 55.69)),
    (3.0128, 1.6468, None),
    (-3.5111, 0.25, (1.544, 56.44)),
    (11.1506, 0.098, None),
    (-14.0499, 0.6838, (1.671, 19.24)),  # 10
    (-4.3304, 0.2834, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.3673, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.04282371, 3.20575e-03, -4.622785e-02, 2.137049e-01, -5.834762e-01, 9.176822e-01, -8.490601e-01, 4.522977e-01, -1.268414e-01, 1.417229e-02),
    3: (0.0, -9.51113e-02, 4.256728e-01, -1.529655e+00, 4.108154e+00, -6.990473e+00, 7.333157e+00, -4.608281e+00, 1.589302e+00, -2.312762e-01),
    4: (6.348333, -3.319156e-01, 1.082934e+00, -3.569635e+00, 1.181807e+01, -2.669824e+01, 3.752242e+01, -3.154688e+01, 1.449065e+01, -2.792922e+00),
    5: (2.78777, -3.403563e-01, 8.470987e-01, -6.795961e-01, -5.306505e+00, 3.848555e+01, -1.18282e+02, 1.938395e+02, -1.632042e+02, 5.497474e+01),
    6: (10.27678, 2.334568e-04, 3.303585e-01, -1.595568e+00, 1.431611e+01, -6.909598e+01, 1.888896e+02, -2.936889e+02, 2.433737e+02, -8.354145e+01),
    7: (1.875369, 1.057963e-01, 3.238804e-01, -2.420271e+00, 1.636205e+01, -6.512658e+01, 1.522144e+02, -2.014805e+02, 1.36031e+02, -3.37595e+01),
    8: (3.771771, -1.624697e-01, 7.951258e-04, 2.274118e-01, -5.53604e-01, 8.372951e-01, -7.984979e-01, 4.387508e-01, -1.241263e-01, 1.396277e-02),
    9: (-10.0, -9.212501e-02, -1.132801e-01, 1.447197e-01, -4.063639e-02, -7.433878e-03, -1.500718e-02, 1.921318e-02, -6.866842e-03, 8.271802e-04),
    10: (41.91399, 3.978002e-02, -1.527106e-01, 1.56449e-01, -5.265836e-02, -1.804212e-02, 2.088253e-02, -6.982947e-03, 1.049933e-03, -5.987902e-05),
    11: (-7.205161, -3.230138e-02, -5.069449e-02, 1.253895e-01, -1.409476e-01, 9.373513e-02, -3.811217e-02, 9.285929e-03, -1.243847e-03, 7.032617e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12124005B2/example-6")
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
