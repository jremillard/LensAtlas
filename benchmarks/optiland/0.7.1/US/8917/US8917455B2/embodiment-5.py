"""US8917455B2/embodiment-5: miniature camera lens, 7 elements, 3.754 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.754 / 3.2
HALF_FIELD = 41.4495

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.5181, 0.4, (1.9027, 31)),  # 1
    (2.6859, 0.5841, None),
    (3.9263, 0.7023, (2.10223, 16.77)),
    (6.3251, 3.975, None),
    (2.3656, 0.8877, (1.59201, 67.02)),  # 5
    (-19.9615, 0.2, None),
    (INF, 0.0, None),  # 7: stop
    (5.6753, 0.6799, (1.85135, 40.1)),
    (-8.0095, 0.5194, (1.82114, 24.06)),
    (5.2122, 1.006, None),  # 10
    (-4.755, 0.4439, (1.77377, 47.17)),
    (241.8954, 1.661, None),
    (-17.7526, 1.002, (1.58347, 30.25)),
    (-5.0153, 0.2387, None),
    (INF, 0.3, (1.51633, 64.14)),  # 15
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-204.602, 6.38593e-03, -1.31082e-03, 6.42265e-05),
    2: (0.14, -4.48908e-03, 3.35561e-03, -7.34479e-04),
    3: (-8.01, -3.58577e-03, 2.02086e-03, -1.85601e-04),
    4: (-27.131, -5.26129e-03, 7.068e-04, -5.83212e-05),
    5: (-1.224, -2.34964e-04, 1.88499e-08, 3.10798e-04),
    6: (-178.856, -8.86247e-03, 7.81377e-03, -1.534e-03),
    8: (6.12, 6.42116e-03, 8.899e-03, -2.09052e-03),
    10: (-38.05, 7.18749e-02, -5.04696e-03, 1.13516e-02),
    11: (-3.616, 4.31319e-03, -1.04263e-03, -3.5336e-03),
    12: (-1640587.993, 1.96904e-02, -4.81382e-03, -6.24215e-04),
    13: (-5.864, 5.12076e-03, -1.13861e-03, 9.49549e-05),
    14: (-2.353, 1.15022e-02, -2.74683e-03, 1.78418e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917455B2/embodiment-5")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
