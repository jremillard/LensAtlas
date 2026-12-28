"""US12687709B2/example-2: camera lens, 16 elements, 102.9 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 102.9 / 2.91
HALF_FIELD = 12.025

ROWS = [  # radius, thickness, (index, Abbe number)
    (-970.6344, 3.13, (1.83481, 42.73)),  # 1
    (-155.1786, 0.2, None),
    (81.0511, 1.2, (1.85451, 25.15)),
    (39.5973, 6.92, (1.59319, 67.9)),
    (1859.7639, 0.2, None),  # 5
    (47.279, 4.1, (1.59319, 67.9)),
    (216.5762, 4.6, None),
    (-224.7372, 1.1, (1.5186, 69.89)),
    (47.2726, 1.597, None),
    (121.819, 1.1, (1.72047, 34.71)),  # 10
    (29.0024, 2.61, (1.94595, 17.98)),
    (45.9042, 25.347, None),
    (INF, 25.096, None),  # 13: stop
    (78.57, 2.4, (1.83481, 42.73)),
    (-637.4162, 0.2, None),  # 15
    (79.2597, 1.1, (1.85451, 25.15)),
    (32.0633, 5.3, (1.59319, 67.9)),
    (-121.6144, 2.2, None),
    (152.5421, 1.1, (1.95375, 32.33)),
    (46.0324, 2.0, None),  # 20
    (95.1769, 1.1, (1.5186, 69.89)),
    (24.2848, 3.2, (1.94595, 17.98)),
    (29.7026, 3.0, None),
    (36.4143, 1.1, (2.00069, 25.46)),
    (22.729, 8.21, (1.8044, 39.61)),  # 25
    (309.1328, 22.99, None),
    (-23.6207, 1.5, (1.5168, 64.14)),
    (-38.5736, 16.836067, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, 1.19399e-05, 2.04728e-08, -7.55581e-11, 2.43965e-13, -1.8636e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12687709B2/example-2")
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
