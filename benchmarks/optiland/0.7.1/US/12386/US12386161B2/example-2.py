"""US12386161B2/example-2: camera lens, 14 elements, 83 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 83 / 1.25
HALF_FIELD = 14.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (75.91, 7.6, (1.76385, 48.5)),  # 1
    (278.185, 0.2, None),
    (81.251, 4.11, (1.59282, 68.6)),
    (137.891, 0.83, None),
    (75.102, 13.89, (1.497, 81.5)),  # 5
    (-89.633, 1.86, (1.8919, 37.1)),
    (128.606, 6.52, None),
    (-1506.651, 4.06, (1.94594, 18)),
    (-117.758, 0.2, None),
    (-19994.632, 1.4, (1.8061, 33.3)),  # 10
    (52.584, 17.27, None),
    (INF, 4.81, None),  # 12: stop
    (-83.985, 1.4, (1.69895, 30.1)),
    (47.79, 10.25, (1.8707, 40.7)),
    (-110.778, 5.29, None),  # 15
    (41.915, 8.74, (1.6968, 55.5)),
    (-173.265, 1.4, (1.69895, 30.1)),
    (89.247, 1.05, None),
    (88.271, 8.63, (1.85135, 40.1)),
    (-134.588, 1.0, None),  # 20
    (71.964, 4.69, (1.92286, 20.9)),
    (-316.497, 1.2, (1.77047, 29.7)),
    (27.7, 8.93, None),
    (-37.015, 2.0, (1.88202, 37.2)),
    (-58.504, 15.69, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -4.61083e-06, -2.59781e-09, -1.59591e-12),
    20: (0.0, -1.47775e-06, -2.06115e-09, -1.05938e-12),
    24: (0.0, 1.57806e-05, -2.19149e-08, 4.05207e-11),
    25: (0.0, 1.37873e-05, -1.94341e-08, 4.25441e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386161B2/example-2")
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
