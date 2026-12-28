"""US12386161B2/example-3: camera lens, 15 elements, 99 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 99 / 1.44
HALF_FIELD = 12.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (86.709, 7.2, (1.618, 63.4)),  # 1
    (369.488, 0.2, None),
    (69.023, 7.29, (1.497, 81.5)),
    (197.73, 0.2, None),
    (61.193, 14.21, (1.497, 81.5)),  # 5
    (-127.175, 2.0, (1.8707, 40.7)),
    (93.34, 0.21, None),
    (95.976, 5.85, (1.497, 81.5)),
    (178.462, 3.01, None),
    (392.711, 3.45, (1.94594, 18)),  # 10
    (-223.486, 0.2, None),
    (247.577, 1.85, (1.83481, 42.7)),
    (40.471, 15.82, None),
    (INF, 4.82, None),  # 14: stop
    (-63.837, 1.4, (1.72825, 28.5)),  # 15
    (44.3, 9.51, (1.8707, 40.7)),
    (-74.293, 6.91, None),
    (43.005, 4.33, (1.72916, 54.7)),
    (141.112, 1.4, (1.69895, 30.1)),
    (66.919, 2.02, None),  # 20
    (114.498, 8.3, (1.7645, 49.1)),
    (-112.43, 1.0, None),
    (89.498, 2.96, (1.92286, 20.9)),
    (1396.785, 1.2, (1.673, 38.3)),
    (29.039, 8.92, None),  # 25
    (-57.271, 2.0, (1.58313, 59.4)),
    (-140.719, 17.24, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, -6.61737e-06, -5.27557e-09, -7.47702e-12),
    22: (0.0, -4.30497e-06, -4.81815e-09, -3.46829e-12),
    26: (0.0, -1.91464e-05, 2.29584e-08, -2.64435e-11),
    27: (0.0, -1.95897e-05, 2.30203e-08, -1.63145e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386161B2/example-3")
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
