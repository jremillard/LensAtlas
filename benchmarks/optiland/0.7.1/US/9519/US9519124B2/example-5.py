"""US9519124B2/example-5: telephoto lens, 13 elements, 294.001 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 294.001 / 4.08
HALF_FIELD = 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (129.538, 6.0, (1.48749, 70.23)),  # 1
    (817.24, 6.518, None),
    (57.205, 13.0, (1.497, 81.54)),
    (257.405, 1.283, None),
    (221.569, 2.0, (1.883, 40.76)),  # 5
    (121.524, 22.702, None),
    (65.565, 1.31, (1.7725, 49.6)),
    (34.985, 10.5, (1.43875, 94.93)),
    (4028.723, 16.955, None),
    (INF, 4.0, None),  # 10: stop
    (-95.863, 4.9, (1.74077, 27.79)),
    (-46.063, 2.2, (1.883, 40.76)),
    (-474.622, 19.286, None),
    (85.349, 1.5, (1.6779, 50.72)),
    (39.644, 5.5, (1.51633, 64.14)),  # 15
    (-367.055, 3.0, None),
    (194.797, 2.979, (1.80518, 25.42)),
    (3169.526, 2.5, (1.72916, 54.68)),
    (31.18, 30.963, None),
    (-136.382, 6.0, (1.84666, 23.78)),  # 20
    (-23.343, 2.5, (1.8081, 22.76)),
    (-67.243, 42.471156, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9519124B2/example-5")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
