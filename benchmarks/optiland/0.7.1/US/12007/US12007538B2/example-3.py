"""US12007538B2/example-3: camera lens, 14 elements, 34.99 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 34.99 / 1.42
HALF_FIELD = 31.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (127.381, 1.8, (1.59655, 63.7)),  # 1
    (27.966, 5.93, None),
    (71.846, 8.57, (2.0009, 28.4)),
    (-99.476, 1.5, (1.62153, 27.8)),
    (100.6, 5.0, None),  # 5
    (-80.0, 1.5, (1.59042, 30.5)),
    (116.123, 5.0, None),
    (98.356, 5.0, (1.77416, 46)),
    (-163.549, 5.0, None),
    (-38.279, 2.0, (1.61159, 28.8)),  # 10
    (50.205, 8.66, (1.7295, 54.6)),
    (-48.242, 5.0, None),
    (INF, 1.5, None),  # 13: stop
    (31.021, 7.98, (1.72916, 54.7)),
    (-433.173, 0.1, None),  # 15
    (50.169, 4.54, (1.95906, 17.5)),
    (-287.517, 1.5, (1.86334, 23.8)),
    (29.408, 11.8, None),
    (-23.235, 1.5, (1.70634, 23.1)),
    (-218.967, 0.1, None),  # 20
    (117.247, 6.46, (1.82583, 39.7)),
    (-24.94, 2.0, None),
    (-45.009, 4.9, (1.44171, 87.9)),
    (-23.041, 0.33, None),
    (-35.162, 1.5, (2.001, 29.1)),  # 25
    (-200.0, 12.45, None),
    (INF, 1.6, (1.51633, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.20851e-06, 4.36996e-11, 1.89636e-12, -1.14969e-14),
    18: (0.0, 1.04852e-05, 1.54221e-08, 1.42616e-10, 0.0),
    21: (0.0, -3.13712e-06, 2.68864e-08, 0.0, 0.0),
    22: (0.0, 1.33639e-05, 3.62501e-09, 9.04413e-11, 0.0),
    25: (0.906819, -7.09774e-06, -4.38224e-09, -6.51962e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12007538B2/example-3")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
