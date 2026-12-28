"""US11300763B2/example-2: telephoto lens, 17 elements, 292.5 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 292.5 / 2.91
HALF_FIELD = 4.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (188.273, 11.23, (1.59349, 67)),  # 1
    (-503.174, 94.27, None),
    (57.957, 11.11, (1.43387, 95.1)),
    (-689.601, 0.2, None),
    (260.836, 1.7, (1.85478, 24.8)),  # 5
    (38.276, 1.73, None),
    (39.048, 8.19, (1.43387, 95.1)),
    (135.287, 7.88, None),
    (46.526, 5.01, (1.89286, 20.4)),
    (135.378, 0.3, None),  # 10
    (72.225, 1.5, (1.8042, 46.5)),
    (30.248, 7.75, (1.43875, 94.7)),
    (188.65, 2.0, None),
    (INF, 1.94, None),  # 14: stop
    (2244.521, 1.1, (1.63854, 55.4)),  # 15
    (36.994, 11.2, None),
    (115.338, 3.47, (1.43875, 94.7)),
    (-76.882, 1.0, None),
    (834.139, 2.43, (1.92286, 20.9)),
    (-87.993, 1.3, (1.56384, 60.7)),  # 20
    (39.072, 3.03, None),
    (-73.039, 1.2, (1.72916, 54.7)),
    (70.746, 2.7, None),
    (68.806, 3.09, (1.51742, 52.4)),
    (-259.482, 10.02, None),  # 25
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 2.0, None),
    (86.337, 8.7, (1.6134, 44.3)),
    (-41.712, 1.7, (1.43875, 94.7)),
    (47.34, 0.75, None),  # 30
    (51.354, 9.49, (1.66565, 35.6)),
    (-54.505, 1.2, (1.94595, 18)),
    (-624.434, 52.99, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.28832e-08, -1.45196e-12, 2.18686e-17, -7.31885e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11300763B2/example-2")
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
