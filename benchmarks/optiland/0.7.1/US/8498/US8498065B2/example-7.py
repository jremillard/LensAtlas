"""US8498065B2/example-7: camera lens, 9 elements, 51.6 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.6 / 1.25
HALF_FIELD = 23.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (81.4768, 5.0, (1.804, 46.57)),  # 1
    (-2838.8241, 0.3, None),
    (33.1597, 7.0, (1.9503, 29.42)),
    (60.4403, 1.4, None),
    (95.328, 2.0, (1.761821, 26.52)),  # 5
    (23.0471, 11.3, None),
    (INF, 7.0, None),  # 7: stop
    (-26.4313, 1.6, (1.805181, 25.42)),
    (-125.7273, 4.6, (1.804, 46.57)),
    (-32.7268, 2.7, None),  # 10
    (-23.4449, 1.7, (1.805181, 25.42)),
    (-64.8415, 5.0, (1.882997, 40.76)),
    (-31.7094, 0.1, None),
    (-187.549, 4.2, (1.882997, 40.76)),
    (-47.396, 0.1, None),  # 15
    (79.1117, 3.8, (1.804, 46.57)),
    (-1019.1299, 37.979445, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498065B2/example-7")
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
