"""US8587880B2/example-3: camera lens, 8 elements, 27.31 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 27.31 / 2.05
HALF_FIELD = 27.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.476, 0.91, (1.801, 35)),  # 1
    (8.028, 5.02, (1.83481, 42.7)),
    (93.997, 3.93, None),
    (INF, 3.29, None),  # 4: stop
    (-16.894, 2.3, (1.83481, 42.7)),  # 5
    (-12.627, 0.49, None),
    (-9.794, 0.91, (1.5927, 35.3)),
    (13.214, 7.08, (1.83481, 42.7)),
    (-16.648, 0.5, None),
    (377.96, 3.59, (1.6935, 53.2)),  # 10
    (-553.78, 3.99, None),
    (-13.326, 1.1, (1.76182, 26.5)),
    (-28.134, 0.2, None),
    (27.317, 2.49, (1.83481, 42.7)),
    (38.133, 2.8, None),  # 15
    (INF, 2.33, (1.5168, 64.2)),
    (INF, 4.053477, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, -6.6965837e-04, 3.931365e-04, -1.3659964e-04, 2.1878484e-05, -1.3010332e-06, -5.7622762e-08, 6.1319096e-10, 5.2758464e-10, 6.2675907e-11, 2.2249927e-12, -4.5830779e-13, -7.62275e-14, -6.9575454e-15, -3.8512124e-16, -8.3667533e-17, 1.1460958e-17, 9.5111154e-18, -8.8840709e-19),
    11: (-1.0, -1.5416151e-03, 2.0514481e-03, -1.5595949e-03, 6.9343117e-04, -1.7579514e-04, 2.2938492e-05, -1.2474966e-06, 1.7599233e-07, -6.314183e-08, 5.2062503e-09, 6.6786641e-10, -9.4598795e-11, -3.2251128e-12, 5.9849831e-13, 2.3319415e-14, -1.1807126e-15, -3.5026568e-16, 1.8755592e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587880B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
