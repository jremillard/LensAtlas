"""US12392992B2/embodiment-1: wide-angle lens, 7 elements, 4.893 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.893 / 1.63
HALF_FIELD = 64.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.3754, 1.3259, (1.81055, 41.1)),  # 1
    (2.2547, 2.6719, None),
    (-5.5191, 3.4034, (1.81055, 41.1)),
    (-5.9294, 0.6098, None),
    (INF, 0.5005, None),  # 5: stop
    (24.0365, 3.8309, (1.61997, 63.9)),
    (-8.9602, 1.4071, None),
    (26.156, 3.7359, (1.618, 63.4)),
    (-6.1741, 0.005, (1.56732, 42.8)),
    (-6.1741, 0.6, (1.92286, 20.9)),  # 10
    (-24.8089, 0.3, None),
    (28.4077, 2.8029, (1.58913, 61.3)),
    (-14.72, 4.784227, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.148365, -5.11309e-03, -1.57488e-04, 1.70729e-05, -5.38841e-07),
    2: (-2.49327, 1.12935e-02, -2.12019e-03, 2.29147e-04, -8.07885e-06),
    3: (-0.199929, -1.78686e-03, -7.58569e-05, -5.95402e-07, -8.54962e-07),
    4: (0.0, -1.08476e-04, -4.76612e-06, 2.43399e-07, -1.53701e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392992B2/embodiment-1")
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
