"""US12019213B2/embodiment-1: miniature camera lens, 8 elements, 8.358 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.358 / 2.4
HALF_FIELD = 21.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.521, None),  # 1: stop
    (2.935, 1.067, (1.5444, 55.82)),
    (-9.684, 0.078, None),
    (111.703, 0.314, (1.661, 20.53)),
    (-41.247, 0.077, None),  # 5
    (-13.239, 0.454, (1.5444, 55.82)),
    (-15.04, 0.101, None),
    (-4.094, 0.299, (1.64, 23.54)),
    (8.606, 0.105, None),
    (2.286, 0.822, (1.5661, 37.71)),  # 10
    (2.107, 1.432, None),
    (-14.217, 0.619, (1.5444, 55.82)),
    (-6.116, 0.293, None),
    (-5.999, 0.792, (1.661, 20.53)),
    (-4.367, 0.384, None),  # 15
    (4.985, 0.486, (1.5346, 55.69)),
    (2.624, 0.728, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.27183, -4.5376e-04, 3.8781e-05, -3.3847e-04, 4.9797e-04, -4.6417e-04, 2.6544e-04, -8.8115e-05, 1.592e-05, -1.1855e-06),
    3: (-53.769, 1.2398e-02, -2.4648e-02, 3.3605e-02, -2.965e-02, 1.8245e-02, -7.6449e-03, 2.0577e-03, -3.162e-04, 2.0848e-05),
    4: (99.0, 2.1508e-02, -4.1067e-02, 4.7224e-02, -4.1554e-02, 2.8331e-02, -1.4018e-02, 4.5139e-03, -8.231e-04, 6.3621e-05),
    5: (99.0, 2.4366e-02, -4.7851e-02, 4.3246e-02, -2.6016e-02, 1.4237e-02, -7.6492e-03, 2.9789e-03, -6.4387e-04, 5.6717e-05),
    6: (-99.0, 5.8674e-03, -3.0661e-02, 3.8205e-02, -2.0092e-02, 3.2394e-03, 2.3618e-03, -1.7014e-03, 4.6215e-04, -4.8102e-05),
    7: (54.421, -3.8537e-02, 1.5452e-02, 1.244e-02, -2.1742e-02, 1.4921e-02, -3.971e-03, -7.7436e-04, 6.8152e-04, -1.0879e-04),
    8: (-14.695, 5.7048e-02, -2.9906e-02, -6.5606e-03, 3.3047e-02, -3.5876e-02, 2.4223e-02, -1.0871e-02, 2.8846e-03, -3.3234e-04),
    9: (30.729, 1.5527e-02, 1.3419e-01, -3.115e-01, 4.5486e-01, -4.5536e-01, 3.1214e-01, -1.3949e-01, 3.6424e-02, -4.1958e-03),
    10: (-12.763, 1.4898e-02, 5.3213e-02, -1.3563e-01, 2.0986e-01, -2.1331e-01, 1.4467e-01, -6.2899e-02, 1.5824e-02, -1.7465e-03),
    11: (-7.0592, 6.9292e-02, -4.8822e-02, 5.2366e-02, -5.7911e-02, 5.5131e-02, -3.8247e-02, 1.7451e-02, -4.6365e-03, 5.4292e-04),
    12: (49.123, 7.6081e-03, -1.9327e-02, 2.356e-02, -1.9984e-02, 1.1344e-02, -4.2406e-03, 1.0031e-03, -1.3596e-04, 8.038e-06),
    13: (2.0237, 5.8919e-02, -8.314e-02, 7.0983e-02, -4.1979e-02, 1.6857e-02, -4.4865e-03, 7.5472e-04, -7.2462e-05, 3.0133e-06),
    14: (-65.011, 4.4349e-02, -7.243e-02, 5.2057e-02, -2.5637e-02, 8.4299e-03, -1.817e-03, 2.4531e-04, -1.8875e-05, 6.4493e-07),
    15: (0.090463, 5.1612e-02, -5.1315e-02, 2.9307e-02, -1.1797e-02, 3.2846e-03, -6.2164e-04, 7.6471e-05, -5.5286e-06, 1.7875e-07),
    16: (-15.153, -3.4894e-02, 1.8792e-03, 2.6657e-03, -1.0728e-03, 2.2069e-04, -2.7144e-05, 1.9933e-06, -8.058e-08, 1.3768e-09),
    17: (-10.558, -2.8745e-02, 5.3292e-03, -9.4257e-04, 2.0051e-04, -4.096e-05, 5.8785e-06, -4.9944e-07, 2.2371e-08, -4.1159e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12019213B2/embodiment-1")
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
