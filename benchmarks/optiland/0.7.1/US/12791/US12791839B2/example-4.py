"""US12791839B2/example-4: camera lens, 5 elements, 23.29 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 23.29 / 8
HALF_FIELD = 42.776

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.005, 1.09, (1.90043, 37.4)),  # 1
    (9.014, 0.68, None),
    (-37.33, 0.4, (1.8081, 22.8)),
    (8.07, 0.11, None),
    (11.644, 1.38, (2.001, 29.1)),  # 5
    (-32.11, 0.16, None),
    (INF, 4.03, None),  # 7: stop
    (-16.915, 1.84, (1.7725, 49.6)),
    (-10.041, 4.26, None),
    (-9.273, 0.85, (1.62004, 36.3)),  # 10
    (-14.975, 12.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791839B2/example-4")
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
