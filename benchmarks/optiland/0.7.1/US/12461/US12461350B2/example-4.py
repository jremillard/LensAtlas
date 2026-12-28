"""US12461350B2/example-4: telephoto lens, 7 elements, 134.5 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 134.5 / 2.05
HALF_FIELD = 9.1145

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.63, 14.0, (1.6524, 55.27)),  # 1
    (-478.9193, 3.0, (1.60342, 38.03)),
    (617.6279, 6.825, None),
    (48.2184, 8.0, (1.71999, 50.27)),
    (100.0115, 3.34, None),  # 5
    (527.3219, 3.0, (1.75692, 31.59)),
    (34.1526, 10.0, None),
    (INF, 31.171, None),  # 8: stop
    (-36.985, 3.0, (1.68893, 31.16)),
    (-446.7241, 6.454, None),  # 10
    (-224.0071, 5.3, (1.76684, 46.78)),
    (-47.0811, 1.0, None),
    (122.1049, 4.011, (1.795, 45.31)),
    (-311.1802, 63.499235, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12461350B2/example-4")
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
