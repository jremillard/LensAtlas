"""US9804372B2/example-3: camera lens, 10 elements, 30 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 30 / 3.6
HALF_FIELD = 24.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.812, 0.7, (1.58313, 59.4)),  # 1
    (7.969, 3.68, None),
    (-190.474, 1.27, (1.85478, 24.8)),
    (-28.319, 3.09, None),
    (-21.18, 0.6, (1.6968, 55.5)),  # 5
    (-36.459, 5.65, None),
    (INF, 3.35, None),  # 7: stop
    (22.38, 3.84, (1.497, 81.5)),
    (-22.323, 1.45, None),
    (-71.851, 0.6, (1.85478, 24.8)),  # 10
    (34.467, 1.94, (1.497, 81.5)),
    (-438.352, 0.15, None),
    (33.224, 3.33, (1.58313, 59.4)),
    (-17.325, 0.5, None),
    (77.106, 1.51, (1.80809, 22.8)),  # 15
    (-82.773, 1.0, (1.7725, 49.6)),
    (16.455, 26.35, None),
    (-31.477, 2.0, (1.48749, 70.2)),
    (-30.109, 13.99, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.375093, -3.42161e-06, 7.08749e-07, -4.04432e-08, 5.14453e-10),
    13: (5.60586, -5.62247e-05, -1.37042e-07, 8.66582e-09, -7.10069e-11),
    14: (0.133673, 6.81269e-05, -2.54151e-08, 9.16855e-09, -6.75387e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9804372B2/example-3")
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
