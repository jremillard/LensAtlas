"""US8587880B2/example-4: camera lens, 8 elements, 23.12 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 23.12 / 2.05
HALF_FIELD = 31.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.67, 0.91, (1.84666, 23.8)),  # 1
    (8.82, 2.51, (1.883, 40.8)),
    (21.86, 0.9, None),
    (INF, 2.45, None),  # 4: stop
    (-21.2, 1.7, (1.83481, 42.7)),  # 5
    (-11.63, 0.22, None),
    (-10.08, 0.91, (1.5927, 35.3)),
    (10.9, 5.52, (1.883, 40.8)),
    (-15.91, 0.5, None),
    (58.91, 2.5, (1.6935, 53.2)),  # 10
    (12.62, 4.36, None),
    (-12.5, 1.1, (1.92286, 18.9)),
    (-22.72, 0.2, None),
    (71.98, 4.09, (1.883, 40.8)),
    (-46.8, 2.8, None),  # 15
    (INF, 2.33, (1.5168, 64.2)),
    (INF, 0.713224, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, -5.7845399e-04, -3.1114502e-04, -1.3052687e-04, 2.4222186e-05, -1.5361505e-06, -6.3113952e-08, 1.4739312e-09, 9.4475152e-10, 1.3608174e-10, 7.1522887e-12, -1.1244077e-12, -3.2802709e-13, -4.805284e-14, -4.1625587e-15, -5.2638979e-17, 9.2147146e-17, 2.4137337e-17, -9.5124792e-19),
    11: (-1.0, -1.5775636e-03, 1.4693119e-03, -1.5715255e-03, 6.9870641e-04, -1.7543789e-04, 2.2915458e-05, -1.2505665e-06, 1.7587861e-07, -6.3133824e-08, 5.2081152e-09, 6.6806378e-10, -9.4587663e-11, -3.2257234e-12, 5.9830787e-13, 2.3276506e-14, -1.1841488e-15, -3.5027018e-16, 1.8859958e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587880B2/example-4")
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
