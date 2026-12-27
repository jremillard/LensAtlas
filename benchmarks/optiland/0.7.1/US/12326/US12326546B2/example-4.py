"""US12326546B2/example-4: wide-angle lens, 14 elements, 20.09 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 20.09 / 1.88
HALF_FIELD = 47.1128

ROWS = [  # radius, thickness, (index, Abbe number)
    (272.7766, 2.276, (1.95375, 32.3)),  # 1
    (1000.0, 0.3, None),
    (41.7835, 1.2, (1.87071, 40.7)),
    (16.8022, 5.4796, None),
    (27.3378, 1.0, (1.59282, 68.6)),  # 5
    (18.7064, 5.8718, None),
    (425.5662, 1.0, (1.497, 81.6)),
    (27.1462, 3.5, None),
    (43.0352, 7.0, (2.00069, 25.5)),
    (-672.9666, 5.0134, None),  # 10
    (-25.8414, 2.7908, (1.80998, 40.9)),
    (-40.0903, 2.3013, None),
    (INF, 3.1846, None),  # 13: stop
    (-455.7271, 5.8703, (1.59282, 68.6)),
    (-22.0574, 0.5, None),  # 15
    (27.2269, 1.0, (2.001, 29.1)),
    (19.941, 0.01, (1.56732, 42.8)),
    (19.941, 9.764, (1.497, 81.6)),
    (-32.9859, 0.5, None),
    (67.5662, 1.0, (1.90366, 31.3)),  # 20
    (21.1224, 5.4089, None),
    (26.5359, 5.3086, (1.772, 50)),
    (60.5037, 2.0967, None),
    (-269.0762, 2.5, (1.80998, 40.9)),
    (1030.7929, 5.8655, None),  # 25
    (134.9112, 4.0, (1.497, 81.6)),
    (219.1237, 18.469707, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (1.0, 1.10368e-04, -1.04634e-07, -1.61096e-09, 5.71498e-12),
    12: (-0.679439, 1.10227e-04, 1.00898e-09, -1.8281e-09, 4.75696e-12),
    22: (0.0, 7.12261e-06, -4.38761e-09, -7.1265e-11, 1.28777e-12),
    23: (0.0, 9.88357e-06, -6.79134e-08, 4.46782e-10, 8.97688e-13),
    24: (0.0, 1.13963e-04, -2.45687e-07, 1.09709e-09, -2.30038e-12),
    25: (0.0, 1.23599e-04, -8.43234e-08, 6.91081e-10, -1.83371e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12326546B2/example-4")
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
