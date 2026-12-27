"""US9625689B2/example-8: camera lens, 13 elements, 28 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 28 / 1.84
HALF_FIELD = 38.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 2.4, (1.741, 52.67)),  # 1
    (25.947, 5.0, None),
    (46.077, 2.1, (1.7725, 49.6)),
    (28.597, 0.2, (1.55389, 38.09)),
    (23.872, 9.01, None),  # 5
    (87.112, 3.61, (1.90366, 31.31)),
    (18648.952, 0.2, None),
    (58.326, 3.81, (1.90366, 31.31)),
    (250.749, 4.0, None),
    (-70.091, 1.3, (1.60614, 37.9)),  # 10
    (48.211, 4.02, (1.74397, 44.85)),
    (986.837, 8.08, None),
    (INF, 0.1, None),  # 13: stop
    (59.349, 5.59, (1.741, 52.67)),
    (-45.974, 1.3, (2.00069, 25.46)),  # 15
    (-61.044, 16.05, None),
    (-25.065, 2.5, (1.84666, 23.78)),
    (118.919, 8.0, (1.7725, 49.6)),
    (-71.765, 1.23, None),
    (-109.608, 2.93, (1.72916, 54.66)),  # 20
    (-45.839, 0.2, None),
    (-156.67, 4.67, (1.804, 46.57)),
    (-32.339, 38.195138, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.1053, -1.44211e-06, -3.86598e-09, -6.08176e-13),
    19: (2.3545, 1.14404e-05, 2.95647e-09, -8.75837e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625689B2/example-8")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
