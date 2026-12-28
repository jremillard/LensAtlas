"""US8937773B2/example-3: wide-angle lens, 13 elements, 1 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23
EPD = 1 / 2.41
HALF_FIELD = 61.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1325.554, 0.6212, (1.491, 57.58)),  # 1
    (7.4289, 3.7707, None),
    (13.1957, 0.4162, (1.72342, 37.95)),
    (4.0341, 1.4244, None),
    (7.3256, 0.3308, (1.744, 44.78)),  # 5
    (2.8139, 1.657, None),
    (-8.8437, 0.7765, (1.62041, 60.29)),
    (5.1102, 1.7161, None),
    (11.1191, 1.2424, (1.8061, 33.27)),
    (INF, 0.1009, None),  # 10
    (14.5924, 1.2424, (1.59551, 39.24)),
    (-8.3081, 1.006, None),
    (3.6808, 1.5189, (1.56732, 42.82)),
    (-5.6102, 0.1864, (1.7725, 49.6)),
    (1.8069, 0.0084, None),  # 15
    (1.8255, 1.2284, (1.61293, 37)),
    (-4.6624, 0.0077, None),
    (-4.449, 0.3106, (1.90366, 31.32)),
    (6.4653, 0.0699, None),
    (2.7234, 0.8138, (1.58313, 59.46)),  # 20
    (-3.5848, 0.0761, None),
    (-35.0929, 0.9318, (1.80518, 25.42)),
    (2.3992, 0.0062, None),  # 23: stop
    (2.474, 0.9209, (1.48749, 70.23)),
    (-2.474, 3.5719, None),  # 25
    (INF, 0.1631, (1.51633, 64.14)),
    (INF, 0.1087, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-11.000009, 1.934011e-03, 2.0320427e-03, -3.0220332e-04, 2.267534e-06, 3.2123121e-06, -2.474699e-07, 4.1804611e-09, -2.2474383e-09, 5.2720664e-10, -2.891857e-11),
    2: (-6.2638545, 4.1369731e-03, 3.3634457e-04, 6.1041369e-04, -7.9183717e-05, -1.1271346e-05, 7.3177322e-07, 1.9903577e-07, -1.8215995e-08, 0.0, 0.0),
    20: (0.0, 0.0, -4.8692941e-03, 0.0, 9.2232103e-04, 0.0, 1.1796139e-03, 0.0, 1.5599362e-03, 0.0, 0.0),
    21: (0.0, 0.0, 1.7839421e-02, 0.0, 1.5506364e-03, 0.0, -1.1658453e-03, 0.0, 3.2966511e-03, 8.9934583e-10, -5.9375786e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8937773B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[24:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
