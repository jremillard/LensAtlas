"""US10746974B2/embodiment-3: telephoto lens, 16 elements, 392 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392 / 2.9
HALF_FIELD = 3.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (148.621, 17.1, (1.497, 81.54)),  # 1
    (1138.319, 123.64, None),
    (109.632, 14.66, (1.437, 95.1)),
    (-189.75, 0.17, None),
    (-182.545, 1.5, (1.8061, 33.27)),  # 5
    (119.511, 2.32, None),
    (111.412, 7.7, (1.437, 95.1)),
    (INF, 16.58, None),
    (68.556, 5.05, (1.89286, 20.36)),
    (121.351, 1.66, None),  # 10
    (68.864, 2.0, (1.834, 37.16)),
    (39.664, 10.51, (1.437, 95.1)),
    (133.146, 6.92, None),
    (INF, 5.0, None),  # 14: stop
    (-523.636, 1.6, (1.618, 63.4)),  # 15
    (63.654, 37.38, None),
    (122.478, 1.4, (1.89286, 20.36)),
    (76.313, 6.79, (1.51742, 52.43)),
    (-91.427, 1.0, None),
    (96.309, 4.44, (1.8061, 33.27)),  # 20
    (-140.978, 1.2, (1.53775, 74.7)),
    (37.054, 5.21, None),
    (-94.207, 1.2, (1.72916, 54.68)),
    (70.291, 3.83, None),
    (150.127, 5.11, (1.65412, 39.68)),  # 25
    (-379.585, 6.25, None),
    (66.985, 9.67, (1.72047, 34.71)),
    (-75.079, 1.5, (1.8081, 22.76)),
    (38384.468, 3.0, None),
    (INF, 2.2, (1.51633, 64.14)),  # 30
    (INF, 65.42, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10746974B2/embodiment-3")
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
