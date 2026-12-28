"""US11782252B2/example-3: camera lens, 13 elements, 24.652 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 24.652 / 1.85
HALF_FIELD = 41.267

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.294, 2.0, (1.98612, 16.5)),  # 1
    (20.659, 8.62, None),
    (124.059, 2.3, (1.58313, 59.4)),
    (34.294, 9.42, None),
    (37.686, 4.6, (2.00272, 19.3)),  # 5
    (3213.278, 7.95, None),
    (-35.25, 1.1, (1.65412, 39.7)),
    (41.565, 1.8, None),
    (38.751, 5.12, (1.95375, 32.3)),
    (-54.359, 1.0, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (40.904, 6.76, (1.618, 63.3)),
    (-20.902, 1.0, (1.8081, 22.8)),
    (120.048, 2.87, None),
    (-27.052, 0.85, (1.53172, 48.8)),  # 15
    (15.508, 6.84, (1.497, 81.5)),
    (-71.726, 0.5, None),
    (28.109, 6.51, (1.72916, 54.7)),
    (-53.978, 5.32, None),
    (-98.87, 1.2, (1.75211, 25)),  # 20
    (221.536, 3.45, None),
    (-149.243, 1.7, (1.88202, 37.2)),
    (84.715, 0.2, None),
    (34.379, 5.14, (1.497, 81.5)),
    (147.518, 13.05, None),  # 25
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.25856e-06, -1.67012e-08, 0.0, 0.0),
    4: (0.0, -1.0245e-05, -3.0779e-08, -2.75699e-11, 5.8953e-14),
    22: (0.0, -1.0948e-04, 4.43415e-07, -9.60874e-10, 0.0),
    23: (0.0, -6.3805e-05, 5.14863e-07, -9.66883e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11782252B2/example-3")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[24:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
