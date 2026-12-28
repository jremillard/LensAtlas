"""US12345863B2/example-3: camera lens, 15 elements, 23.4 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 23.4 / 1.85
HALF_FIELD = 42.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (142.4574, 1.8, (1.65844, 50.83)),  # 1
    (21.6, 6.396, None),
    (38.1, 1.55, (1.5168, 64.13)),
    (23.612, 0.05, (1.5138, 52.97)),
    (19.2059, 6.142, None),  # 5
    (63.1783, 1.6, (1.49782, 82.57)),
    (23.3698, 6.266, (1.95, 29.37)),
    (36.0387, 3.68884, None),
    (54.5725, 3.9, (1.804, 46.6)),
    (-466.6331, 6.97027, None),  # 10
    (39.5691, 5.0, (1.95375, 32.33)),
    (-40.6795, 1.1, (1.84666, 23.8)),
    (54.0179, 4.38, None),
    (INF, 4.408, None),  # 14: stop
    (-24.1356, 1.1, (1.62004, 36.4)),  # 15
    (75.2494, 0.2, None),
    (28.7803, 7.3, (1.49782, 82.57)),
    (-30.0589, 0.2, None),
    (35.1599, 8.1, (1.49782, 82.57)),
    (-19.4891, 1.2, (1.95375, 32.33)),  # 20
    (-97.0841, 0.2, None),
    (53.3925, 4.2, (1.963, 24.11)),
    (-93.6556, 7.70512, None),
    (-501.9657, 1.4, (1.861, 37.1)),
    (126.9062, 7.01357, None),  # 25
    (-29.3391, 1.6, (1.861, 37.1)),
    (-35.7143, 14.9578, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-1.0, 4.66669e-07, -6.88717e-09, -2.30899e-11, 5.43815e-14, -1.92e-16),
    24: (0.0, -1.88541e-05, -8.03342e-08, 2.03164e-10, 1.24201e-12, -1.0143e-14),
    25: (0.0, 6.60646e-06, -1.50187e-07, 7.59419e-10, -1.80547e-12, -2.1528e-15),
    26: (0.0, 2.96788e-05, -5.5423e-07, 1.09418e-09, 8.5172e-13, 3.5278e-16),
    27: (0.0, 4.49265e-05, -4.55643e-07, 1.1696e-09, 1.42886e-12, -5.4944e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12345863B2/example-3")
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
