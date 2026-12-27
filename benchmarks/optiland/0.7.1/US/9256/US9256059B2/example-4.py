"""US9256059B2/example-4: camera lens, 18 elements, 18.5 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 18.5 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.832, 2.3, (1.72916, 54.67)),  # 1
    (22.758, 5.71, None),
    (41.464, 0.08, (1.514, 53)),
    (31.0, 1.9, (1.72916, 54.67)),
    (19.022, 7.8, None),  # 5
    (217.416, 1.89, (1.8042, 46.5)),
    (29.74, 0.08, (1.514, 53)),
    (24.392, 7.15, None),
    (42.198, 5.19, (1.68893, 31.16)),
    (-191.291, 26.89, None),  # 10
    (43.386, 2.0, (1.80518, 25.46)),
    (25.144, 0.01, (1.514, 42.8)),
    (25.144, 3.83, (1.64769, 33.84)),
    (-1413.103, 6.06, None),
    (INF, 1.9, None),  # 15: stop
    (20.205, 6.61, (1.497, 81.61)),
    (-31.13, 0.01, (1.514, 42.8)),
    (-31.13, 2.5, (1.72916, 54.67)),
    (-147.824, 1.0, None),
    (41.294, 1.37, (1.7725, 49.62)),  # 20
    (11.607, 0.01, (1.514, 42.8)),
    (11.607, 7.37, (1.497, 81.61)),
    (-18.185, 0.01, (1.514, 42.8)),
    (-18.185, 2.0, (1.7725, 49.62)),
    (60.429, 1.24, None),  # 25
    (999.957, 4.24, (1.58313, 59.39)),
    (-23.539, 37.7, None),
    (INF, 1.9, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (2.501, 9.645e-06, -4.182e-09, -8.855e-12, -1.018e-14, -2.952e-17, -9.759e-21),
    8: (-5.646, 3.812e-05, -1.391e-07, 1.895e-10, -2.501e-13, 1.792e-17, -9.759e-21),
    26: (0.0, 2.251e-05, 1.967e-07, 1.352e-09, 1.091e-11, 0.0, 0.0),
    27: (-12.375, -9.225e-05, 1.138e-06, -7.236e-09, 5.015e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9256059B2/example-4")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
