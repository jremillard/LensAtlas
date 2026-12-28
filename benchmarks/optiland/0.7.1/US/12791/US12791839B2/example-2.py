"""US12791839B2/example-2: camera lens, 5 elements, 23.29 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 23.29 / 8
HALF_FIELD = 42.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.834, 1.02, (1.51742, 52.4)),  # 1
    (-25.826, 0.06, None),
    (INF, 0.47, None),  # 3: stop
    (-7.218, 0.4, (1.7888, 28.4)),
    (47.558, 0.3, None),  # 5
    (-30.165, 1.15, (1.90043, 37.4)),
    (-9.008, 1.62, None),
    (-25.232, 1.77, (1.8707, 40.7)),
    (-9.587, 6.38, None),
    (-8.488, 0.85, (1.8515, 40.8)),  # 10
    (-20.683, 12.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791839B2/example-2")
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
