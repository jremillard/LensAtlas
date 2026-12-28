"""US12782697B2/example-4: camera lens, 29 elements, 8.5 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31
EPD = 8.5 / 1.75
HALF_FIELD = 32.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2952.65, 6.0, (1.834, 37.2)),  # 1
    (382.14, 1.8, None),
    (388.866, 24.4, (1.43387, 95.1)),
    (-700.716, 0.2, None),
    (765.028, 9.43, (1.497, 81.5)),  # 5
    (26529.279, 24.09, None),
    (344.6, 19.76, (1.43387, 95.1)),
    (-3028.73, 0.25, None),
    (273.926, 18.29, (1.43387, 95.1)),
    (1815.209, 1.5, None),  # 10
    (203.605, 14.56, (1.497, 81.5)),
    (418.214, 3.66, None),
    (-358.516, 2.2, (2.0033, 28.3)),
    (44.279, 10.21, None),
    (-75.144, 1.45, (1.83481, 42.7)),  # 15
    (49.982, 10.13, (1.92286, 18.9)),
    (-63.542, 2.73, None),
    (-47.373, 2.0, (1.883, 40.8)),
    (-457.413, 292.86, None),
    (147.898, 11.09, (1.6968, 55.5)),  # 20
    (-277.541, 1.34, None),
    (131.804, 17.76, (1.43875, 94.7)),
    (-129.837, 2.54, None),
    (296.713, 2.6, (1.85478, 24.8)),
    (99.836, 4.46, None),  # 25
    (115.985, 2.5, (1.85478, 24.8)),
    (77.127, 11.08, (1.497, 81.5)),
    (1707.174, 0.2, None),
    (149.309, 8.66, (1.60311, 60.6)),
    (-462.589, 2.97, None),  # 30
    (INF, 5.34, None),  # 31: stop
    (-106.815, 1.4, (1.883, 40.8)),
    (47.773, 1.11, None),
    (38.578, 3.75, (1.92286, 18.9)),
    (95.74, 4.68, None),  # 35
    (-58.027, 1.7, (1.804, 46.5)),
    (-87.803, 7.41, None),
    (123.415, 1.5, (1.804, 46.5)),
    (31.454, 4.72, (1.84666, 23.9)),
    (65.618, 6.14, None),  # 40
    (-32.583, 1.5, (1.8919, 37.1)),
    (228.719, 8.25, (1.51633, 64.1)),
    (-26.927, 10.97, None),
    (58.804, 7.65, (1.51742, 52.4)),
    (-68.745, 1.4, None),  # 45
    (-185.002, 1.5, (1.883, 40.8)),
    (49.093, 8.07, (1.48749, 70.2)),
    (-58.823, 0.2, None),
    (74.377, 9.29, (1.51742, 52.4)),
    (-39.928, 1.5, (1.883, 40.8)),  # 50
    (-244.656, 0.2, None),
    (101.898, 7.21, (1.53996, 59.5)),
    (-113.528, 5.93, None),
    (INF, 33.0, (1.60859, 46.4)),
    (INF, 13.2, (1.51633, 64.2)),  # 55
    (INF, 13.92, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (1.59939, 2.63147e-07, 1.04493e-06, 9.06039e-08, -2.62173e-08, 3.91967e-09, -3.03736e-10, 6.19665e-12, 8.93863e-13, -8.33928e-14, 3.23638e-15, -7.3488e-17, 1.64495e-18, -4.16695e-20, 5.15456e-22),
    21: (6.69742, -7.03642e-08, 4.04488e-07, 1.48648e-09, -7.32603e-11, 5.87324e-13, 5.42241e-14, -2.59047e-15, 7.31719e-17, -4.36458e-20, -2.97911e-20, -6.18036e-22, 3.60991e-23, -3.45818e-25, -2.06168e-28),
    29: (5.30341, -1.19884e-07, -2.55551e-07, 9.75693e-09, -8.14464e-10, 2.57406e-11, -2.37375e-13, -1.5234e-14, 5.04334e-16, 2.00987e-18, -1.38421e-19, -6.42083e-21, 8.53415e-23, 4.85077e-24, -8.26363e-26),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12782697B2/example-4")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
