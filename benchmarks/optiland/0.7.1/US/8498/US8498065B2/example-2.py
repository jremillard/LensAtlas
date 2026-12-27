"""US8498065B2/example-2: camera lens, 7 elements, 51.61 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.61 / 1.45
HALF_FIELD = 23.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.2387, 6.0, (1.834807, 42.71)),  # 1
    (565.2751, 0.1, None),
    (28.1185, 4.4, (2.00069, 25.46)),
    (45.6886, 1.5, None),
    (78.8809, 2.0, (1.86074, 23.06)),  # 5
    (19.8082, 9.3, None),
    (INF, 7.7, None),  # 7: stop
    (-19.2024, 1.8, (1.805181, 25.42)),
    (-125.5269, 6.0, (1.788001, 47.37)),
    (-29.9331, 0.2, None),  # 10
    (-92.9638, 5.5, (1.834807, 42.71)),
    (-33.8967, 0.1, None),
    (112.4183, 3.3, (1.772499, 49.6)),
    (-161.9377, 38.487429, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498065B2/example-2")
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
