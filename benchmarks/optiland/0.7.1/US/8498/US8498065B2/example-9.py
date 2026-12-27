"""US8498065B2/example-9: camera lens, 7 elements, 51.6 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.6 / 2.06
HALF_FIELD = 25.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.5356, 4.0, (1.799516, 42.22)),  # 1
    (154.2377, 1.0, None),
    (24.8887, 2.0, (1.834807, 42.71)),
    (16.7477, 7.0, None),
    (17.2732, 2.5, (2.0196, 21.45)),  # 5
    (16.8254, 8.0, None),
    (INF, 9.0, None),  # 7: stop
    (-20.4694, 1.5, (1.86074, 23.06)),
    (547.0172, 8.2, (1.754999, 52.32)),
    (-25.9174, 1.0, None),  # 10
    (-113.9151, 4.3, (1.834807, 42.71)),
    (-37.7986, 0.5, None),
    (391.9984, 3.3, (1.903658, 31.31)),
    (-161.9377, 54.94759, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498065B2/example-9")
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
