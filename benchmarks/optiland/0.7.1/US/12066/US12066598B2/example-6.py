"""US12066598B2/example-6: camera lens, 11 elements, 24.72 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 24.72 / 1.85
HALF_FIELD = 41.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (83.021, 1.5, (1.51633, 64.1)),  # 1
    (18.741, 3.88, None),
    (43.536, 1.5, (1.48749, 70.2)),
    (22.9, 10.5, None),
    (26.464, 5.0, (1.90043, 37.4)),  # 5
    (-129.459, 2.04, None),
    (-120.297, 4.88, (1.83481, 42.7)),
    (-23.035, 1.01, (1.72825, 28.5)),
    (201.055, 1.7, None),
    (INF, 4.54, None),  # 10: stop
    (59.005, 1.51, (1.804, 46.5)),
    (1194.251, 3.16, None),
    (-19.019, 1.05, (1.85478, 24.8)),
    (38.0, 6.43, (1.58313, 59.4)),
    (-27.217, 0.15, None),  # 15
    (80.132, 5.24, (1.91082, 35.3)),
    (-43.861, 1.5, None),
    (-117.059, 2.41, (1.7725, 49.6)),
    (-49.631, 10.5, None),
    (-23.346, 1.5, (1.51742, 52.4)),  # 20
    (-53.345, 11.01, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 1.37287e-05, 7.17992e-09, 3.79205e-10, -1.27723e-12, -3.75238e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12066598B2/example-6")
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
