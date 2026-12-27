"""US12800889B2/example-2: camera lens, 13 elements, 87.387 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 87.387 / 1.86
HALF_FIELD = 21.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.237, 6.84, (1.84666, 23.8)),  # 1
    (176.058, 0.201, None),
    (47.311, 7.706, (1.59319, 67.9)),
    (-10977.113, 2.0, (1.84666, 23.8)),
    (30.989, 2.743, None),  # 5
    (40.022, 5.341, (1.59319, 67.9)),
    (158.515, 2.6, None),
    (288.236, 3.092, (1.945944, 18)),
    (-101.965, 1.1, (1.85, 27)),
    (58.937, 13.859, None),  # 10
    (INF, 4.529, None),  # 11: stop
    (-38.826, 1.1, (1.72, 43.6)),
    (1908.0, 0.2, None),
    (63.919, 7.36, (1.6968, 55.5)),
    (-78.285, 6.736, None),  # 15
    (305.745, 7.228, (1.7725, 49.6)),
    (-38.87, 1.1, (1.84666, 23.8)),
    (-58.392, 16.744, None),
    (-329.356, 4.313, (1.84666, 23.8)),
    (-57.876, 1.6, (1.48749, 70.3)),  # 20
    (88.263, 8.353, None),
    (-38.199, 1.6, (1.834, 37.2)),
    (-96.156, 9.104066, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -4.42907e-06, 2.27606e-10, -3.87693e-12, 4.36472e-15),
    21: (0.0, -3.09349e-06, -4.12964e-09, 3.11255e-12, -9.85811e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12800889B2/example-2")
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
