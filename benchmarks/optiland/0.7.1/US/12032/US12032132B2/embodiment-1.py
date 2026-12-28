"""US12032132B2/embodiment-1: miniature camera lens, 8 elements, 7.39 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.39 / 1.69
HALF_FIELD = 23.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.923, None),  # 1: stop
    (2.634, 1.323, (1.5444, 55.82)),
    (13.193, 0.041, None),
    (15.61, 0.336, (1.5661, 37.71)),
    (40.604, 0.034, None),  # 5
    (10.045, 0.23, (1.67, 19.39)),
    (4.09, 0.339, None),
    (6.109, 0.422, (1.5444, 55.82)),
    (7.635, 0.077, None),
    (7.082, 0.25, (1.661, 20.53)),  # 10
    (7.922, 0.849, None),
    (-7.124, 0.25, (1.67, 19.39)),
    (-6.366, 0.291, None),
    (100.422, 0.42, (1.6153, 25.94)),
    (-72.75, 1.442, None),  # 15
    (-5.027, 0.65, (1.5444, 55.82)),
    (8.859, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.172, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.14568, 1.2066e-04, -2.7402e-03, 3.6675e-03, -2.757e-03, 1.1374e-03, -2.6698e-04, 3.1883e-05, -1.4471e-06, -8.1109e-09),
    3: (3.7324, -6.3534e-03, -2.7356e-04, -1.485e-03, 1.2464e-03, -4.3973e-04, 8.7209e-05, -9.7533e-06, 4.7897e-07, -1.4169e-09),
    4: (52.591, -9.7497e-03, 3.5185e-03, -3.855e-03, 3.6433e-03, -1.7222e-03, 4.9184e-04, -8.4916e-05, 8.4384e-06, -4.1504e-07),
    5: (-213.83, -6.0887e-04, 5.9519e-03, -1.0061e-02, 1.1207e-02, -7.0736e-03, 2.7579e-03, -6.6826e-04, 9.2297e-05, -5.5007e-06),
    6: (6.621, -3.9912e-03, 4.1106e-04, -3.7428e-03, 4.7861e-03, -3.3125e-03, 1.4521e-03, -3.996e-04, 6.3422e-05, -4.357e-06),
    7: (3.3142, -1.5711e-02, 2.715e-03, -3.5265e-03, 1.2573e-03, 7.1102e-04, -9.0775e-04, 3.929e-04, -8.0682e-05, 7.0794e-06),
    8: (-24.198, -7.0424e-03, -9.5486e-03, 2.4128e-02, -3.2415e-02, 2.4904e-02, -1.163e-02, 3.2916e-03, -5.196e-04, 3.5656e-05),
    9: (-131.47, -6.7583e-02, 8.715e-02, -7.2095e-02, 3.3032e-02, -8.0643e-03, 5.5137e-04, 2.1605e-04, -5.6371e-05, 4.4776e-06),
    10: (-75.41, -8.7109e-02, 1.0762e-01, -8.6961e-02, 3.799e-02, -8.0447e-03, -9.4066e-05, 4.4791e-04, -9.1563e-05, 6.5391e-06),
    11: (-18.061, -4.2165e-02, 3.2968e-02, -2.463e-02, 8.3807e-03, -8.9893e-04, -3.0315e-04, 1.2025e-04, -1.6807e-05, 1.0611e-06),
    12: (10.837, -6.12e-03, -7.1859e-03, -3.4382e-03, 1.129e-03, -5.5657e-04, 8.001e-05, -6.0893e-06, 4.4096e-06, -2.0773e-06),
    13: (-0.87797, -1.2312e-02, -7.0074e-03, 1.1371e-03, -1.365e-03, 5.4755e-04, -8.2207e-05, 1.3739e-07, -4.3225e-06, 6.0362e-07),
    14: (226.92, -4.875e-02, -7.9054e-03, -1.5537e-04, 6.9592e-04, -2.498e-04, 7.4825e-05, -2.2303e-05, -5.6324e-06, 1.0542e-06),
    15: (226.93, -3.2759e-02, -7.4032e-03, 1.4722e-03, -1.1882e-05, 7.0782e-06, -1.0322e-05, -2.0874e-06, -4.5305e-08, 2.1054e-07),
    16: (-21.507, -3.8542e-02, 8.9751e-03, -3.2091e-03, 8.1377e-04, -1.2171e-04, 7.3454e-06, 1.3831e-06, -3.4559e-07, 2.1921e-08),
    17: (6.9072, -3.1814e-02, 8.2546e-03, -2.3115e-03, 3.612e-04, -2.695e-05, 1.0169e-07, 7.253e-08, 2.0362e-09, -3.602e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12032132B2/embodiment-1")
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
