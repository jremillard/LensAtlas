"""US11262546B2/example-2: miniature camera lens, 7 elements, 4.25 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.25 / 1.65
HALF_FIELD = 39.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.49, None),  # 1: stop
    (1.8062, 0.8122, (1.544, 55.57)),
    (4.5882, 0.1221, None),
    (3.662, 0.22, (1.671, 19.24)),
    (3.2414, 0.1858, None),  # 5
    (INF, 0.1455, None),
    (23.5022, 0.4805, (1.544, 55.57)),
    (-3.3797, 0.0627, None),
    (-3.8478, 0.2772, (1.671, 19.24)),
    (380.7736, 0.2708, None),  # 10
    (6.2051, 0.3287, (1.671, 19.24)),
    (2.2667, 0.1231, None),
    (2.3158, 0.5133, (1.639, 23.52)),
    (-2.9606, 0.4536, None),
    (-2.1696, 0.394, (1.607, 28.92)),  # 15
    (3.9609, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2187, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.7059977, 1.984529e-02, -5.61551e-03, 9.400518e-03, -7.143014e-03, 4.756611e-03, -1.745779e-03, 0.0),
    3: (10.5777, -8.005677e-02, 4.463799e-02, -6.450336e-02, 6.088273e-02, -3.379272e-02, 6.701528e-03, 0.0),
    4: (7.476512, -1.321686e-01, 2.521612e-02, 3.779911e-03, 2.901174e-02, -3.627248e-02, 1.119668e-02, 0.0),
    5: (-18.73787, 1.019797e-02, -3.14702e-02, 1.128305e-02, 1.286189e-01, -1.574885e-01, 6.050582e-02, 0.0),
    7: (-0.1138449, -1.623832e-02, -7.994545e-03, 1.093909e-02, -8.391019e-02, 8.855462e-02, -3.840407e-02, 0.0),
    8: (6.18301, 2.332734e-01, -5.295503e-01, 7.980199e-01, -8.653226e-01, 5.036202e-01, -1.141315e-01, 0.0),
    9: (-1.629599, 1.874101e-01, -5.760892e-01, 8.645217e-01, -9.476647e-01, 5.942831e-01, -1.631839e-01, 1.072884e-02),
    10: (0.0, -2.572345e-02, -2.72427e-02, -5.839866e-02, 1.081483e-01, -7.326931e-02, 2.208479e-02, -2.086277e-03),
    11: (2.708593, -2.769768e-01, 3.112997e-01, -2.358037e-01, 1.837008e-02, 8.495911e-02, -4.850001e-02, 8.09581e-03),
    12: (-2.519305, -4.564387e-01, 4.41452e-01, -4.159167e-01, 2.509377e-01, -8.255548e-02, 1.391122e-02, -9.603689e-04),
    13: (0.2689841, -1.585516e-01, 1.293593e-01, -1.368721e-01, 5.452412e-02, -9.037906e-03, 5.793461e-04, -1.336638e-05),
    14: (-25.62834, 4.195296e-03, 1.191443e-01, -1.379141e-01, 6.244411e-02, -1.418117e-02, 1.603912e-03, -7.161594e-05),
    15: (-8.575217, -2.240239e-01, 1.360247e-01, -3.235785e-02, 1.727269e-03, 6.10643e-04, -1.095353e-04, 5.382637e-06),
    16: (0.1139115, -1.817883e-01, 1.169606e-01, -5.15161e-02, 1.381571e-02, -2.166375e-03, 1.805711e-04, -6.139628e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262546B2/example-2")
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
