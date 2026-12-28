"""US10816773B2/embodiment-3: miniature camera lens, 6 elements, 3.648 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.648 / 2.05
HALF_FIELD = 38.465

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.7, 0.215, (1.959, 17.47)),
    (1.272, 0.035, None),
    (1.317, 0.572, (1.545, 55.99)),
    (30.486, 0.163, None),  # 5
    (2.539, 0.22, (1.661, 20.37)),
    (2.657, 0.379, None),
    (-3.501, 0.306, (1.535, 56.09)),
    (-2.235, 0.377, None),
    (-0.933, 0.262, (1.671, 19.24)),  # 10
    (-1.162, 0.035, None),
    (2.462, 1.055, (1.804, 46.58)),
    (1.678, 0.77, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.83174, -1.2048e-01, 4.6744e-02, -6.4978e-02, 2.184e-04, -6.2755e-03, 8.1191e-02, -5.3262e-02),
    3: (-2.7648, -1.473e-01, 1.3503e-01, -9.7259e-02, -1.8033e-01, 2.0038e-01, 1.656e-01, -1.8715e-01),
    4: (0.3886, -2.4918e-01, 2.1673e-01, -1.4902e-01, -1.7831e-01, 1.1966e-01, 2.6696e-01, -2.6885e-01),
    5: (0.0, -1.4206e-01, 1.6667e-01, -1.886e-01, 3.9849e-02, 5.3431e-02, -6.0373e-02, 5.7319e-03),
    6: (-5.9643, -2.0805e-01, -1.749e-03, 8.2711e-04, 3.9905e-02, -4.5745e-02, -1.0043e-01, 1.5765e-01),
    7: (-8.3649, -1.1892e-01, -8.1555e-02, 3.9896e-02, 8.0243e-02, -1.0051e-01, -1.0704e-01, 1.586e-01),
    8: (0.0, -1.8858e-01, -1.1393e-02, -9.5773e-02, 4.698e-02, 5.6876e-02, -2.1007e-02, 1.6494e-02),
    9: (2.9298, -1.2347e-01, 3.1262e-02, 2.9996e-02, -5.9948e-03, 2.2325e-02, 4.2047e-02, -1.7169e-02),
    10: (-5.1076, -4.7825e-02, -1.1423e-02, -4.0924e-03, 1.3597e-02, -4.6591e-03, -1.1785e-02, 4.005e-03),
    11: (-3.8811, 4.4912e-03, -1.8364e-02, 5.6952e-03, 9.4859e-04, 3.7444e-04, 2.032e-04, -1.8862e-04),
    12: (-25.109, -9.2709e-02, 2.0585e-02, 2.226e-05, -2.1438e-04, -3.8263e-05, -6.9895e-06, 1.7876e-06),
    13: (-9.7336, -4.2606e-02, 9.2373e-03, -1.5226e-03, 9.6058e-05, 1.1412e-06, 1.3318e-07, -6.5955e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10816773B2/embodiment-3")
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
