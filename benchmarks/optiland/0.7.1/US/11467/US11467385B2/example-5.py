"""US11467385B2/example-5: camera lens, 15 elements, 87.51 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 87.51 / 2.92
HALF_FIELD = 13.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (237.159, 3.97, (1.59522, 67.7)),  # 1
    (-138.265, 0.14, None),
    (70.172, 4.92, (1.59522, 67.7)),
    (-213.463, 1.27, None),
    (-136.032, 1.19, (1.8081, 22.8)),  # 5
    (184.319, 0.19, None),
    (31.946, 4.06, (1.8081, 22.8)),
    (26.285, 1.23, None),
    (33.957, 4.15, (1.59522, 67.7)),
    (2307.01, 0.94, None),  # 10
    (-309.389, 0.99, (1.883, 40.8)),
    (31.039, 5.19, None),
    (-63.445, 0.84, (1.76385, 48.5)),
    (42.029, 3.79, (1.8081, 22.8)),
    (-93.464, 31.4, None),  # 15
    (INF, 3.0, None),  # 16: stop
    (925.313, 5.66, (1.48749, 70.2)),
    (-36.874, 3.01, None),
    (42.04, 5.55, (1.6516, 58.5)),
    (-70.827, 1.1, (1.963, 24.1)),  # 20
    (-144.265, 1.74, None),
    (-42.225, 1.13, (1.734, 51.5)),
    (61.187, 7.78, None),
    (1917.613, 4.8, (1.76385, 48.5)),
    (-36.897, 27.29, None),  # 25
    (-50.032, 4.0, (2.00069, 25.5)),
    (124.454, 0.02, None),
    (110.649, 4.55, (1.48749, 70.2)),
    (-254.409, 21.52, None),
    (INF, 1.5, (1.51633, 64.1)),  # 30
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467385B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
