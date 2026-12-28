"""US10746974B2/embodiment-6: telephoto lens, 17 elements, 784 mm, f/5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 784 / 5.8
HALF_FIELD = 1.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (223.003, 14.48, (1.53775, 74.7)),  # 1
    (-3450.162, 138.02, None),
    (113.049, 13.26, (1.437, 95.1)),
    (-327.029, 0.22, None),
    (-301.122, 1.5, (1.834, 37.34)),  # 5
    (130.462, 0.64, None),
    (88.571, 10.07, (1.437, 95.1)),
    (498.274, 42.23, None),
    (84.302, 3.64, (1.89286, 20.36)),
    (128.304, 0.5, None),  # 10
    (94.662, 2.0, (1.7725, 49.6)),
    (43.939, 8.71, (1.43387, 95.1)),
    (131.943, 12.59, None),
    (INF, 9.83, None),  # 14: stop
    (1362.772, 1.5, (1.60311, 60.64)),  # 15
    (85.457, 42.15, None),
    (132.671, 1.2, (1.89286, 20.36)),
    (34.498, 6.06, (1.6398, 34.46)),
    (-136.656, 1.0, None),
    (76.687, 4.33, (1.76182, 26.52)),  # 20
    (-71.885, 1.2, (1.72916, 54.68)),
    (40.105, 4.02, None),
    (-77.013, 1.2, (1.76385, 48.51)),
    (273.973, 6.94, None),
    (52.952, 3.83, (1.6727, 32.1)),  # 25
    (-282.362, 55.89, None),
    (-45.375, 1.2, (1.43875, 94.66)),
    (46.056, 8.45, (1.59551, 39.24)),
    (-30.267, 1.3, (1.92286, 20.88)),
    (-67.314, 5.68, None),  # 30
    (INF, 2.2, (1.51633, 64.14)),
    (INF, 77.45, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10746974B2/embodiment-6")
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
