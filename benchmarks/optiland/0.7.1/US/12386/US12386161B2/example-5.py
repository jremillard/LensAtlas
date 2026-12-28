"""US12386161B2/example-5: camera lens, 15 elements, 84 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 84 / 1.44
HALF_FIELD = 14.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (90.525, 4.22, (1.76385, 48.5)),  # 1
    (209.644, 0.2, None),
    (61.314, 6.71, (1.59522, 67.7)),
    (204.455, 0.2, None),
    (50.907, 12.2, (1.497, 81.5)),  # 5
    (-130.72, 1.6, (1.8061, 33.3)),
    (72.226, 3.99, None),
    (155.728, 3.81, (1.94594, 18)),
    (-273.024, 0.2, None),
    (493.162, 1.4, (1.673, 38.3)),  # 10
    (34.6, 13.37, None),
    (INF, 1.57, None),  # 12: stop
    (323.382, 1.4, (1.73465, 28.3)),
    (24.447, 6.95, (1.8707, 40.7)),
    (86.688, 6.2, None),  # 15
    (37.184, 4.58, (1.90043, 37.4)),
    (282.676, 1.4, (1.68167, 31.4)),
    (38.658, 3.09, None),
    (86.149, 6.0, (1.85135, 40.1)),
    (-89.241, 1.0, None),  # 20
    (355.236, 5.36, (2.00069, 25.5)),
    (-41.762, 1.2, (1.77047, 29.7)),
    (32.53, 9.05, None),
    (-28.121, 1.2, (1.85478, 24.8)),
    (-48.897, 0.15, None),  # 25
    (207.303, 4.46, (2.001, 29.1)),
    (-93.322, 13.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -1.35818e-05, -1.76204e-08, -5.55965e-11),
    20: (0.0, -9.59369e-06, -1.3257e-08, -3.11565e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386161B2/example-5")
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
