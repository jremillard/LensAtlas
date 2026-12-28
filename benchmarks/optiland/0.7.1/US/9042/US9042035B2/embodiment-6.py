"""US9042035B2/embodiment-6: miniature camera lens, 5 elements, 7.498 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.498 / 1.87
HALF_FIELD = 33.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.171, 1.56, (1.53113, 55.75)),  # 1
    (-21.305, 0.0, None),
    (INF, 0.452, None),  # 3: stop
    (-5.92, 0.6, (1.65055, 21.53)),
    (-600.0, 0.587, None),  # 5
    (3.176, 0.83, (1.53113, 55.75)),
    (4.693, 0.8, None),
    (-29.682, 1.48, (1.53113, 55.75)),
    (-2.188, 0.777, None),
    (-2.362, 0.6, (1.53113, 55.75)),  # 10
    (7.787, 0.313, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.375e-03, -6.011e-04, 1.447e-04, -4.706e-05, 0.0),
    2: (0.0, -2.173e-03, -5.832e-04, -4.442e-04, 5.117e-05, 0.0),
    4: (0.0, 7.991e-03, -9.641e-04, -6.472e-04, 1.141e-04, 0.0),
    5: (0.0, -2.81e-03, 2.123e-03, -6.564e-04, 6.648e-05, 0.0),
    6: (0.0, -1.865e-02, 9.913e-04, -1.235e-04, -1.869e-08, 0.0),
    7: (0.0, -3.072e-03, -2.242e-03, 2.795e-04, -2.85e-05, 0.0),
    8: (0.0, 4.275e-04, 3.206e-04, -1.842e-04, -1.07e-05, 0.0),
    9: (-4.789, -1.432e-02, 4.78e-03, -7.789e-04, 4.104e-05, 0.0),
    10: (-6.21, -1.045e-02, 6.585e-04, -2.012e-04, 2.408e-06, 0.0),
    11: (0.6878, -1.158e-02, 8.186e-04, -8.38e-05, 3.277e-06, -4.327e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9042035B2/embodiment-6")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
