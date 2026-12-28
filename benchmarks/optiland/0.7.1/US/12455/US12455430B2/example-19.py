"""US12455430B2/example-19: camera lens, 12 elements, 36.05 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 36.05 / 1.87
HALF_FIELD = 31.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-500.0, 2.0, (1.5927, 35.3)),  # 1
    (26.4474, 11.431, None),
    (54.58955, 3.977, (1.94594, 18)),
    (151.93034, 2.197, None),
    (INF, 0.0, None),  # 5
    (INF, 10.067, None),
    (40.90811, 5.557, (1.76801, 49.2)),
    (-104.02802, 0.2, None),
    (29.51647, 6.609, (1.59319, 67.9)),
    (-42.76988, 1.5, (1.69895, 30.1)),  # 10
    (23.53316, 6.21, None),
    (INF, 4.594, None),  # 12: stop
    (INF, 2.09, (1.49782, 82.6)),
    (-74.673, 2.012, None),
    (-18.81061, 1.1, (1.64769, 33.7)),  # 15
    (-248.50402, 1.512, None),
    (118.78898, 4.866, (1.77377, 47.2)),
    (-28.64501, 0.2, None),
    (-125.10532, 6.4, (1.49782, 82.6)),
    (-22.16547, 2.5, None),  # 20
    (-66.18341, 4.709, (1.94594, 18)),
    (-24.96921, 1.9, (1.80518, 25.4)),
    (-199.98195, 2.935, None),
    (-38.28094, 1.9, (1.64769, 33.7)),
    (INF, 10.5, None),  # 25
    (INF, 1.6, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 3.16584e-07, 2.6039e-09, -1.78975e-11, 5.41316e-14),
    8: (0.0, 4.344e-08, -4.51994e-10, -7.8008e-12, 3.78367e-14),
    17: (0.0, -3.61366e-06, 5.25325e-08, -5.32628e-12, 1.1702e-14),
    18: (0.0, 2.00858e-05, 3.18374e-08, 2.71615e-10, -4.03272e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455430B2/example-19")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
