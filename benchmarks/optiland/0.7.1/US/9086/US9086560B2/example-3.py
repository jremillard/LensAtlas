"""US9086560B2/example-3: wide-angle lens, 16 elements, 13 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 13 / 2.7
HALF_FIELD = 45.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (847.458, 3.0, (1.651, 56.2)),  # 1
    (28.102, 13.6, None),
    (63.747, 3.0, (1.7725, 49.6)),
    (36.375, 10.66, None),
    (-86.215, 1.8, (1.59522, 67.7)),  # 5
    (119.429, 9.23, None),
    (-44.775, 2.0, (1.92286, 18.9)),
    (1714.442, 8.42, (1.65412, 39.7)),
    (-33.074, 26.4, None),
    (197.128, 5.33, (1.72825, 28.5)),  # 10
    (-72.257, 33.64, None),
    (29.603, 3.08, (1.80809, 22.8)),
    (185.07, 0.65, None),
    (-407.908, 1.6, (1.7725, 49.6)),
    (31.864, 8.85, None),  # 15
    (-75.223, 3.59, (1.48749, 70.2)),
    (-17.417, 1.6, (1.883, 40.8)),
    (-24.703, 1.3, None),
    (INF, 5.72, None),  # 19: stop
    (87.982, 1.6, (1.85026, 32.3)),  # 20
    (17.503, 7.94, (1.51633, 64.1)),
    (-17.841, 1.26, None),
    (-16.468, 1.6, (1.85026, 32.3)),
    (49.812, 6.27, (1.51633, 64.1)),
    (-33.178, 4.38, None),  # 25
    (598.893, 9.69, (1.43875, 94.9)),
    (-23.442, 0.5, None),
    (397.652, 3.3, (1.80809, 22.8)),
    (-109.486, 2.75, None),
    (INF, 37.84, (1.51633, 64.1)),  # 30
    (INF, 19.5, (1.80518, 25.4)),
    (INF, 7.115291, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.36304e-05, -1.77502e-08, 2.19429e-11, -1.54325e-14, 5.27346e-18),
    3: (0.0, -1.34503e-05, 8.2944e-09, -8.27574e-13, -2.30687e-14, 2.89696e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9086560B2/example-3")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
