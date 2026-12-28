"""US12838425B2/example-4: camera lens, 13 elements, 48.61 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 48.61 / 1.44
HALF_FIELD = 23.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (-77.699, 1.1, (1.72047, 34.7)),  # 1
    (65.828, 6.03, None),
    (717.957, 1.5, (1.77047, 29.7)),
    (33.249, 13.6, (1.76385, 48.5)),
    (-117.421, 0.21, None),  # 5
    (54.033, 7.93, (2.00069, 25.5)),
    (-320.908, 3.37, None),
    (99.154, 1.3, (1.65412, 39.7)),
    (58.728, 14.26, None),
    (INF, 12.72, None),  # 10: stop
    (-28.46, 5.37, (1.497, 81.5)),
    (-21.8, 1.0, (1.85478, 24.8)),
    (-125.854, 0.1, None),
    (53.605, 8.84, (1.497, 81.5)),
    (-43.06, 3.29, None),  # 15
    (131.304, 6.95, (1.804, 46.5)),
    (-47.702, 2.01, None),
    (68.927, 8.62, (1.83481, 42.7)),
    (-36.506, 1.25, (1.74951, 35.3)),
    (30.422, 7.72, None),  # 20
    (-46.017, 1.2, (1.6134, 44.3)),
    (38.811, 5.73, (1.92286, 20.9)),
    (-5026.441, 13.98, None),
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -5.58992e-06, -5.81792e-10, 2.77849e-12, -3.56043e-15, 8.7491e-17),
    17: (0.0, 2.98915e-06, -2.19539e-09, 1.86567e-11, -5.02691e-14, 1.50963e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12838425B2/example-4")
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
# From surface 23, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[22:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
