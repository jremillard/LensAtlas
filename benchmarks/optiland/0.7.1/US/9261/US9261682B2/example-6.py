"""US9261682B2/example-6: camera lens, 15 elements, 40.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 40.8 / 2.88
HALF_FIELD = 14.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.1028, 2.3, (1.90366, 31.32)),  # 1
    (50.5589, 0.77, None),
    (50.286, 9.56, (1.497, 81.54)),
    (-268.1012, 0.15, None),
    (50.9358, 7.09, (1.497, 81.54)),  # 5
    (435.6754, 1.0, None),
    (135.7187, 4.83, (1.91082, 35.25)),
    (-44.3532, 1.6, (1.6968, 55.53)),
    (22.022, 2.51, (1.92286, 18.9)),
    (27.5103, 4.81, None),  # 10
    (-33.5645, 1.5, (1.91082, 35.25)),
    (96.0071, 36.772, None),
    (INF, 1.25, None),  # 13: stop
    (25.2663, 4.02, (1.72, 41.98)),
    (63.0228, 4.62, None),  # 15
    (21.6993, 5.14, (1.497, 81.54)),
    (917.3736, 0.21, None),
    (150.9604, 1.3, (1.90366, 31.32)),
    (21.4446, 0.72, None),
    (22.879, 3.3, (1.497, 81.54)),  # 20
    (43.6271, 0.77, None),
    (16.1524, 4.84, (1.58313, 59.38)),
    (-150.0281, 2.324, None),
    (-89.8561, 1.2, (1.8061, 40.92)),
    (16.2721, 3.341, None),  # 25
    (47.5311, 2.07, (1.92286, 20.88)),
    (96.4449, 7.492, None),
    (198.8617, 3.43, (1.7432, 49.34)),
    (-54.0459, 29.525, None),
    (INF, 4.0, (1.51633, 64.14)),  # 30
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.6222, -3.8497e-05, 1.9927e-09, -1.5528e-09, 7.7231e-12),
    23: (0.0, 4.4637e-05, 1.4329e-07, -1.6623e-09, 1.9521e-11),
    25: (-1.0646, 4.2772e-06, -9.2262e-09, -1.0765e-10, 0.0),
    29: (4.7637, 3.1439e-06, 7.8968e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261682B2/example-6")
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
