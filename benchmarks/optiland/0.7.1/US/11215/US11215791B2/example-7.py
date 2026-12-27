"""US11215791B2/example-7: wide-angle lens, 6 elements, 2.41 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.41 / 2
HALF_FIELD = 65.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1000.0, 0.3898, (1.535, 55.66)),  # 1
    (4.6147, 0.5886, None),
    (INF, 0.05, None),  # 3: stop
    (-80.0, 0.25, (1.661, 20.37)),
    (6.438, 0.08, None),  # 5
    (3.889, 0.5527, (1.544, 55.86)),
    (-1.9124, 0.02, None),
    (2.2863, 0.25, (1.535, 55.66)),
    (2.0683, 0.45, None),
    (-3.1072, 1.0535, (1.544, 55.86)),  # 10
    (-0.8529, 0.02, None),
    (2.1182, 0.5226, (1.661, 20.37)),
    (0.7791, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5935, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 7.626435e-02, -3.114358e-02, 3.461076e-03, 1.140529e-03, -1.659191e-03, 3.408773e-04, 0.0, 0.0, 0.0),
    2: (0.0, 1.27761e-01, -1.902449e-02, -8.805721e-02, 1.451236e-01, -1.452295e-01, 4.423401e-02, 2.975078e-03, 0.0, 0.0),
    4: (0.0, -1.185431e-03, -1.711177e-01, 9.509902e-01, -3.075639e+00, 4.863482e+00, -3.101594e+00, 0.0, 0.0, 0.0),
    5: (0.0, 1.98889e-03, -1.588755e-02, -6.298665e-03, 5.265459e-01, -1.07064e+00, 1.012521e+00, -4.259268e-01, 0.0, 0.0),
    6: (0.0, -3.484249e-02, -7.840409e-02, 1.260429e-02, 1.558134e-01, -1.453471e-01, 4.769505e-02, 0.0, 0.0, 0.0),
    7: (-0.08995137, -4.587174e-02, -2.636755e-02, 9.769221e-03, -6.785887e-02, 2.185526e-02, 7.17814e-02, -1.077498e-01, 5.604373e-02, 0.0),
    8: (0.0, -1.005059e-01, -2.304975e-02, 5.460353e-02, -2.531854e-02, 2.851181e-02, -3.498027e-02, 1.986883e-02, -4.247568e-03, 0.0),
    9: (0.0, -5.888152e-02, -7.638769e-02, 9.173152e-02, -3.849825e-02, -4.74887e-04, 6.286599e-03, -2.288462e-03, 2.669516e-04, 0.0),
    10: (0.0, 1.165431e-01, -8.506862e-02, 5.947683e-02, -2.230808e-02, 4.445036e-03, -8.71872e-04, 9.545266e-08, -7.744983e-05, 0.0),
    11: (-3.423312, -3.769127e-02, -6.744414e-02, 1.173146e-01, -1.081991e-01, 6.301345e-02, -2.153152e-02, 4.184447e-03, -4.301274e-04, 1.58485e-05),
    12: (-1.537427, -1.425119e-01, 3.298424e-02, -2.180513e-02, 7.721345e-03, -2.546367e-03, 5.939486e-04, -8.208226e-05, -9.584363e-06, 0.0),
    13: (-4.849514, -3.03427e-02, -1.272925e-02, 1.28564e-02, -5.703174e-03, 1.592232e-03, -2.872829e-04, 3.235514e-05, -2.069043e-06, 5.776456e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215791B2/example-7")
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
