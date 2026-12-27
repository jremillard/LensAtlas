"""US11754807B2/example-2: miniature camera lens, 4 elements, 2.49 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.49 / 2
HALF_FIELD = 39.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.4362, 0.3869, (1.544, 55.93)),
    (8.4895, 0.3501, None),
    (-8.4935, 0.348, (1.671, 19.24)),
    (6.5818, 0.2047, None),  # 5
    (-5.1494, 0.6941, (1.535, 55.69)),
    (-0.6575, 0.0382, None),
    (2.4157, 0.4273, (1.535, 55.69)),
    (0.5816, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.4887, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.6083119, 2.736335e-01, -6.479182e+00, 7.948164e+01, -6.120656e+02, 2.998906e+03, -9.416302e+03, 1.833274e+04, -2.016711e+04, 9.577422e+03),
    3: (-0.02356106, -1.279459e-01, -1.730705e+00, 2.205103e+01, -1.897268e+02, 9.702521e+02, -3.039543e+03, 5.689591e+03, -5.829291e+03, 2.510927e+03),
    4: (6.726057, -6.511023e-01, 3.799502e+00, -4.374215e+01, 3.006793e+02, -1.332588e+03, 3.764024e+03, -6.500155e+03, 6.277734e+03, -2.602881e+03),
    5: (47.53408, -2.602159e-01, -5.382183e-01, 7.09183e+00, -4.26191e+01, 1.459654e+02, -3.072272e+02, 3.969777e+02, -2.885133e+02, 9.036005e+01),
    6: (1.708454, 8.126334e-02, -3.971399e-01, 2.167388e+00, -5.423063e+00, 6.548075e+00, -3.063635e+00, -5.335051e-01, 6.358798e-01, 0.0),
    7: (-6.29396, -1.259868e+00, 5.52114e+00, -1.809949e+01, 4.232143e+01, -6.620858e+01, 6.789421e+01, -4.360956e+01, 1.581305e+01, -2.45877e+00),
    8: (0.2117546, -5.486238e-01, 7.200783e-01, -6.926012e-01, 4.741539e-01, -2.387909e-01, 1.060233e-01, -4.253465e-02, 1.130099e-02, -1.295854e-03),
    9: (-4.286504, -2.791426e-01, 3.789363e-01, -4.070574e-01, 3.165104e-01, -1.737037e-01, 6.46325e-02, -1.530673e-02, 2.061684e-03, -1.196326e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11754807B2/example-2")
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
