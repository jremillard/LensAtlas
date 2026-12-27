"""US12601898B2/example-7: telephoto lens, 14 elements, 145.66 mm, f/8.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 145.66 / 8.25
HALF_FIELD = 10.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.7942, 1.5004, (1.91082, 35.25)),  # 1
    (108.7645, 0.0997, None),
    (24.2556, 2.9593, (1.497, 81.54)),
    (783.5374, 1.3941, None),
    (-79.0677, 1.5001, (1.64, 60.21)),  # 5
    (383.3119, 0.65, (1.59833, 20.31)),
    (490.4342, 1.8522, None),
    (42.0909, 1.6651, (1.90366, 31.32)),
    (17.183, 3.1591, (1.497, 81.54)),
    (-101.4058, 2.8157, None),  # 10
    (INF, 2.0738, None),  # 11: stop
    (31.0121, 2.7441, (1.74693, 51.01)),
    (15.0369, 2.5103, (1.56732, 42.81)),
    (24.106, 8.7158, None),
    (-78.5559, 1.8375, (1.85025, 30.05)),  # 15
    (-10.7712, 1.5099, (1.816, 46.55)),
    (22.9573, 1.9919, None),
    (24.2583, 4.1493, (1.60342, 38.01)),
    (-13.2263, 1.5005, (1.788, 47.52)),
    (47.0185, 5.9424, None),  # 20
    (47.2146, 6.3316, (1.62004, 36.26)),
    (-29.7474, 3.6742, None),
    (-25.8573, 1.3996, (1.94595, 17.98)),
    (-54.7644, 32.0661, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 0.082348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    7: (0.0, -2.1272702e-06, -3.1648017e-08, 1.0381418e-09, -8.9155235e-12, -3.401735e-13, 8.9702198e-15, -7.6335774e-17, 2.6597878e-19, -8.1110642e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12601898B2/example-7")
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
