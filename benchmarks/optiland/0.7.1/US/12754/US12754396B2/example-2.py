"""US12754396B2/example-2: wide-angle lens, 16 elements, 25.028 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 25.028 / 2.58
HALF_FIELD = 48.5653

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.4798, 1.9, (1.72916, 54.7)),  # 1
    (17.7977, 5.1626, None),
    (19.5569, 1.4075, (1.51633, 64.1)),
    (14.4083, 11.8338, None),
    (-104.6011, 1.215, (1.497, 81.6)),  # 5
    (47.102, 0.01, (1.56732, 42.8)),
    (47.102, 4.786, (1.80518, 25.5)),
    (542.229, 6.3193, None),
    (-19.6495, 1.1, (1.92286, 20.9)),
    (-35.5397, 0.35, None),  # 10
    (85.8125, 7.9722, (1.81055, 41.1)),
    (-46.7702, 0.9356, None),
    (40.5856, 1.1, (1.8061, 33.3)),
    (20.6395, 0.01, (1.56732, 42.8)),
    (20.6395, 8.1458, (1.55032, 75.5)),  # 15
    (-27.683, 3.6304, None),
    (INF, 3.4763, None),  # 17: stop
    (254.3544, 2.817, (1.98612, 16.5)),
    (-64.6254, 0.4096, None),
    (-53.8755, 1.5506, (1.68948, 31)),  # 20
    (35.267, 10.7609, None),
    (85.0306, 7.3267, (1.5941, 60.5)),
    (-29.7123, 5.8852, None),
    (-38.4317, 1.1, (1.85451, 25.2)),
    (45.2517, 0.01, (1.56732, 42.8)),  # 25
    (45.2517, 6.7895, (1.51633, 64.1)),
    (-44.32, 16.1959, None),
    (INF, 1.8, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 9.54293e-06, -1.64489e-07, 3.04689e-10, -5.63399e-13, 0.0),
    4: (-1.10056, 4.20301e-05, -1.90745e-07, 4.02908e-10, -1.26027e-12, 6.23089e-16),
    11: (0.0, 1.9076e-05, 4.03766e-08, 2.0266e-11, -4.20963e-13, 1.91389e-16),
    12: (0.0, 2.54671e-05, 6.21091e-08, 1.85956e-11, 7.07399e-13, -3.75896e-15),
    20: (0.0, 1.2334e-05, -1.71693e-07, 1.4013e-09, -4.63411e-12, 0.0),
    21: (0.0, 1.83635e-05, -1.65064e-07, 1.266e-09, -3.91893e-12, 0.0),
    27: (0.0, 1.81562e-05, 8.31766e-11, 1.93659e-11, -2.45165e-14, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12754396B2/example-2")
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
# From surface 27, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[26:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
