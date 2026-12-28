"""US8937773B2/example-2: wide-angle lens, 12 elements, 1 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 1 / 2.42
HALF_FIELD = 61.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1325.9571, 0.6214, (1.491, 57.58)),  # 1
    (7.4311, 3.7842, None),
    (13.4516, 0.407, (1.72342, 37.95)),
    (4.0142, 1.3346, None),
    (6.5423, 0.2796, (1.744, 44.78)),  # 5
    (2.8754, 1.6544, None),
    (-10.6098, 0.2734, (1.62041, 60.29)),
    (5.1241, 2.3038, None),
    (9.9221, 2.3286, (1.8061, 33.27)),
    (-9.9221, 1.4399, None),  # 10
    (3.3276, 1.2366, (1.56732, 42.82)),
    (-5.3306, 0.1864, (1.7725, 49.6)),
    (1.8166, 0.0079, None),
    (1.8351, 1.1542, (1.60342, 38.03)),
    (-4.9676, 0.0079, None),  # 15
    (-4.7133, 0.3107, (1.90366, 31.32)),
    (6.1924, 0.0699, None),
    (2.7242, 0.814, (1.58313, 59.46)),
    (-3.5859, 0.0761, None),
    (-35.1036, 0.9321, (1.80518, 25.42)),  # 20
    (2.3999, 0.0062, None),  # 21: stop
    (2.4748, 0.9212, (1.48749, 70.23)),
    (-2.4748, 3.573, None),
    (INF, 0.1631, (1.51633, 64.14)),
    (INF, 0.1087, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-11.000009, 1.9328352e-03, 2.03019e-03, -3.01836e-04, 2.2640893e-06, 3.2064571e-06, -2.4694374e-07, 4.1703046e-09, -2.2412966e-09, 5.2560606e-10, -2.882201e-11),
    2: (-6.2638545, 4.1344581e-03, 3.3603791e-04, 6.0967174e-04, -7.9063426e-05, -1.1250802e-05, 7.3021737e-07, 1.9855221e-07, -1.8166215e-08, 0.0, 0.0),
    18: (0.0, 0.0, -4.8648545e-03, 0.0, 9.209199e-04, 0.0, 1.1771058e-03, 0.0, 1.5556732e-03, 0.0, 0.0),
    19: (0.0, 0.0, 1.7823156e-02, 0.0, 1.5482808e-03, 0.0, -1.1633665e-03, 0.0, 3.2876421e-03, 8.9661546e-10, -5.9177528e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8937773B2/example-2")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
