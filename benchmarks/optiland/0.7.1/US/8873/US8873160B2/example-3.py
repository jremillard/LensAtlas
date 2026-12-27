"""US8873160B2/example-3: telephoto lens, 13 elements, 65.91 mm, f/3.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 65.91 / 3.11
HALF_FIELD = 9.475

ROWS = [  # radius, thickness, (index, Abbe number)
    (-153.12, 4.5, (1.66725, 47.37)),  # 1
    (-38.005, 0.1, None),
    (66.243, 3.59, (1.63406, 57.95)),
    (-103.232, 1.3, None),
    (-39.947, 1.6, (1.87823, 37.39)),  # 5
    (-265.288, 0.1, None),
    (25.464, 4.06, (1.488, 70.2)),
    (-203.232, 2.81, None),
    (-80.026, 1.2, (1.73089, 54.45)),
    (16.544, 3.02, None),  # 10
    (-55.279, 1.2, (1.64209, 33.33)),
    (15.66, 3.07, (1.8613, 33.03)),
    (-74.942, 5.01, None),
    (INF, 8.0, None),  # 14: stop
    (71.138, 2.96, (1.488, 70.2)),  # 15
    (-63.595, 0.1, None),
    (117.51, 4.0, (1.68743, 56.22)),
    (-15.265, 1.2, (1.85801, 27.46)),
    (-32.758, 0.1, None),
    (39.116, 1.2, (1.60188, 60.4)),  # 20
    (14.742, 26.28, None),
    (-25.495, 1.2, (1.49563, 69.29)),
    (40.0, 4.5, (1.83692, 43.46)),
    (-36.907, 19.47, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873160B2/example-3")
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
